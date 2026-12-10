import csv
import os
import time
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from prompts import PROMPTS

MODEL = "gemini-3.6-flash"
TEMPERATURE = 0.0
DELAY_SECONDS = 10

PAPERS_DIR = Path("papers")
OUTPUT_DIR = Path("outputs")


def ask_gemini(client, uploaded, prompt, config, tries=6):
    wait = 30
    for attempt in range(1, tries + 1):
        try:
            return client.models.generate_content(model=MODEL, contents=[uploaded, prompt], config=config)
        except Exception as err:
            busy = any(code in str(err) for code in ("503", "429", "UNAVAILABLE", "timed out")) or "Timeout" in type(err).__name__
            if attempt == tries or not busy:
                raise
            print(f"\n    Server busy ({str(err)[:40]}...). Waiting {wait} s and trying again ...", end=" ", flush=True)
            time.sleep(wait)
            wait *= 2


def output_path(paper, prompt_name):
    ext = "json" if prompt_name.startswith("D") else "md"
    return OUTPUT_DIR / paper.stem / f"{prompt_name[0]}.{ext}"


def main():
    load_dotenv()
    if not os.getenv("GEMINI_API_KEY"):
        raise SystemExit("GEMINI_API_KEY not found. Create a .env file (see README).")

    papers = sorted(PAPERS_DIR.glob("*.pdf"))
    if not papers:
        raise SystemExit("No PDF files found in the papers/ folder.")

    OUTPUT_DIR.mkdir(exist_ok=True)
    client = genai.Client(http_options={"timeout": 120_000})   # give up on a request after 2 minutes

    log_path = OUTPUT_DIR / "run_log.csv"
    new_log = not log_path.exists()
    with open(log_path, "a", newline="", encoding="utf-8") as log_file:
        log = csv.writer(log_file)
        if new_log:
            log.writerow(["date", "paper", "prompt", "model", "seconds", "answer_words"])

        for paper in papers:
            todo = [p for p in PROMPTS if not output_path(paper, p).exists()]
            if not todo:
                print(f"{paper.name}: all prompts already done, skipping")
                continue

            print(f"\nUploading {paper.name} ...")
            uploaded = client.files.upload(file=paper)

            for prompt_name in todo:
                print(f"  {prompt_name} ... ", end="", flush=True)
                start = time.time()
                config = {"temperature": TEMPERATURE}
                if prompt_name.startswith("D"):
                    config["response_mime_type"] = "application/json"   # JSON mode: forces valid JSON
                response = ask_gemini(client, uploaded, PROMPTS[prompt_name], config)
                seconds = round(time.time() - start, 1)
                answer = response.text or ""

                out_file = output_path(paper, prompt_name)
                out_file.parent.mkdir(parents=True, exist_ok=True)
                out_file.write_text(answer, encoding="utf-8")   # exactly what Gemini answered
                log.writerow([datetime.now().isoformat(timespec="seconds"), paper.stem,
                              prompt_name, MODEL, seconds, len(answer.split())])
                log_file.flush()
                print(f"done ({seconds}s) -> {out_file}")
                time.sleep(DELAY_SECONDS)

    print("\nAll done. Your answers are in the outputs/ folder.")


if __name__ == "__main__":
    main()
