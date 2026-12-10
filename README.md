### Research Paper Simplifier

#### Papers

1. Attention Is All You Need (2017): https://arxiv.org/abs/1706.03762
2. Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (2022): https://arxiv.org/abs/2201.11903
3. Large Language Models are Zero-Shot Reasoners (2022): https://arxiv.org/abs/2205.11916
4. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020): https://arxiv.org/abs/2005.11401

#### Files

- `run.py`: sends each paper to Gemini with each prompt and saves the answers
- `prompts.py`: the four prompts
- `check_quotes.py`: checks Prompt D's JSON answers and verifies that every evidence quote appears in the paper
- `outputs/`: one folder per paper with Gemini's answers to each prompt (`A.md`, `B.md`, `C.md`, `D.json`), plus `quote_check.csv`
- `evaluation.csv`: our evaluation of all 96 answers

All results are already saved in `outputs/`

#### How to run

1. `pip install -r requirements.txt`
2. Create a file called `.env` containing `GEMINI_API_KEY=your-key` (free key from https://aistudio.google.com/apikey)
3. Download the papers above into a folder called `papers/`
4. `python run.py`, then `python check_quotes.py`
