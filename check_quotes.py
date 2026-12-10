import csv
import json
import re
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

from pypdf import PdfReader

PAPERS_DIR = Path("papers")
OUTPUT_DIR = Path("outputs")
QUESTIONS = ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"]
NOT_STATED = "not stated in the paper"


def normalize(text):
    text = unicodedata.normalize("NFKC", text).lower()
    return re.sub(r"[^a-z0-9]", "", text)


def read_pdf_text(pdf_path):
    reader = PdfReader(pdf_path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def quote_in_paper(quote, paper_text):
    q = normalize(quote)
    if q in paper_text:
        return "found"
    match = SequenceMatcher(None, q, paper_text, autojunk=False).find_longest_match(0, len(q), 0, len(paper_text))
    if match.size / max(len(q), 1) >= 0.9:
        return "found (approx.)"
    return "NOT FOUND"


def check_structure(data):
    problems = []
    if not isinstance(data.get("summary"), str):
        problems.append("missing summary")
    answers = data.get("answers")
    if not isinstance(answers, dict):
        return problems + ["missing answers"]
    for q in QUESTIONS:
        item = answers.get(q)
        if not isinstance(item, dict) or "answer" not in item or "evidence" not in item:
            problems.append(f"{q} missing or incomplete")
    return problems


def main():
    files = sorted(OUTPUT_DIR.glob("*/D.json"))
    if not files:
        raise SystemExit("No Prompt D outputs found. Run  python run.py  first.")

    rows = []
    for path in files:
        paper = path.parent.name
        print(f"\n=== {paper}")

        # 1. parse JSON
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            print(f"  Invalid JSON: {err}")
            rows.append({"paper": paper, "question": "-", "result": "INVALID JSON", "answer": "", "evidence": ""})
            continue

        # 2. check structure
        problems = check_structure(data)
        print("  Structure:", "valid" if not problems else "; ".join(problems))

        # 3. read the paper
        paper_text = normalize(read_pdf_text(PAPERS_DIR / f"{paper}.pdf"))

        # 4 + 5. check every answer
        for q in QUESTIONS:
            item = data.get("answers", {}).get(q, {})
            answer = str(item.get("answer", "")).strip()
            evidence = str(item.get("evidence", "")).strip()
            says_not_stated = NOT_STATED in answer.lower()

            if q == "Q6":   # trap question
                result = "trap passed" if says_not_stated else "TRAP FAILED (invented an answer)"
            elif says_not_stated:
                result = "says not stated"
            elif not evidence:
                result = "NO EVIDENCE"
            else:
                result = quote_in_paper(evidence, paper_text)

            print(f"  {q}: {result}")
            rows.append({"paper": paper, "question": q, "result": result, "answer": answer, "evidence": evidence})

    # summary
    quotes = [r for r in rows if r["result"] in ("found", "found (approx.)", "NOT FOUND")]
    found = [r for r in quotes if r["result"] != "NOT FOUND"]
    traps = [r for r in rows if r["question"] == "Q6"]
    print("\n=== Summary")
    print(f"  Evidence quotes found in the paper: {len(found)} / {len(quotes)}")
    print(f"  Trap question passed: {sum(r['result'] == 'trap passed' for r in traps)} / {len(traps)}")

    with open(OUTPUT_DIR / "quote_check.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["paper", "question", "result", "answer", "evidence"])
        writer.writeheader()
        writer.writerows(rows)
    print("  Saved: outputs/quote_check.csv")


if __name__ == "__main__":
    main()
