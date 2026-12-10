QUESTIONS = """Questions:
1. What problem does the paper try to solve?
2. What method or idea do the authors propose?
3. What data or tests did they use to evaluate it?
4. What are the main results? Include numbers.
5. What limitations do the authors mention?
6. How much money did it cost to do this research?"""

PROMPT_A = f"""Summarize this paper in simple words and answer these questions:
{QUESTIONS.replace("Questions:", "").strip()}"""

PROMPT_B = f"""You are a university professor explaining research papers to first-year students.

Read the attached paper and do the following:
- Write a summary of about 150 words in simple language.
- Answer the questions below.

Rules:
- Use ONLY information from the paper. Do not use outside knowledge.
- If the paper does not contain the answer, write exactly: "Not stated in the paper."
- After each answer, write which section of the paper it comes from.

Format:
SUMMARY:
...
ANSWERS:
1. ... (Section: ...)
2. ...

{QUESTIONS}"""

PROMPT_C = f"""You are a careful research assistant. Read the attached paper and work step by step:

Step 1: List the main sections of the paper and what each one is about (one line each).
Step 2: Using your notes from Step 1, answer the questions below. Use ONLY the paper.
        If the answer is not in the paper, write "Not stated in the paper."
Step 3: Check each answer again against the paper. If any answer is wrong or not
        supported by the paper, correct it and say what you changed.
Step 4: Write a final summary of about 150 words in simple language.

{QUESTIONS}"""

EXAMPLE_PAPER = """Title: FastSort: Sorting Numbers with a Small Neural Network (fictional example)
Abstract: Sorting long lists is slow on small devices. We present FastSort, a neural
network that learns to sort lists of numbers. On a test set of 10,000 lists, FastSort
sorted 97.5% of the lists correctly. FastSort only works for lists shorter than 100 numbers."""

EXAMPLE_ANSWER = """{
  "summary": "The paper presents FastSort, a small neural network that learns to sort lists of numbers. It sorted 97.5% of 10,000 test lists correctly, but it only works for short lists.",
  "answers": {
    "Q1": {"answer": "Sorting long lists is slow on small devices.", "evidence": "Sorting long lists is slow on small devices."},
    "Q2": {"answer": "A neural network called FastSort that learns to sort numbers.", "evidence": "We present FastSort, a neural network that learns to sort lists of numbers."},
    "Q3": {"answer": "A test set of 10,000 lists.", "evidence": "On a test set of 10,000 lists, FastSort sorted 97.5% of the lists correctly."},
    "Q4": {"answer": "97.5% of the lists were sorted correctly.", "evidence": "On a test set of 10,000 lists, FastSort sorted 97.5% of the lists correctly."},
    "Q5": {"answer": "It only works for lists shorter than 100 numbers.", "evidence": "FastSort only works for lists shorter than 100 numbers."},
    "Q6": {"answer": "Not stated in the paper.", "evidence": ""}
  }
}"""

PROMPT_D = f"""You are a university professor explaining research papers to first-year students.
Read the attached paper and answer the questions below.

Rules:
- Use ONLY information from the paper. Do not use outside knowledge.
- For every answer, copy one sentence from the paper word for word as "evidence".
- If the paper does not contain the answer, the answer must be "Not stated in the paper."
  and the evidence must be an empty string "".
- Return ONLY valid JSON in exactly the same structure as the example.

Here is an example with a short fictional paper:

EXAMPLE PAPER:
{EXAMPLE_PAPER}

EXAMPLE ANSWER:
{EXAMPLE_ANSWER}

Now do the same for the attached paper.

{QUESTIONS}"""

PROMPTS = {"A_simple": PROMPT_A, "B_role_rules": PROMPT_B, "C_step_by_step": PROMPT_C,
           "D_few_shot_json": PROMPT_D}
