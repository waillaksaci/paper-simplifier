**SUMMARY:**

Large language models (LLMs) are known for solving tasks when given a few examples (few-shot learning). However, for complex multi-step reasoning—such as solving math word problems or logical puzzles—models traditionally required human-crafted, step-by-step example prompts (Few-shot Chain-of-Thought) to perform well. 

This paper shows that LLMs are surprisingly capable zero-shot reasoners. The authors propose "Zero-shot-CoT," a simple, task-agnostic method that adds a trigger phrase like "Let’s think step by step" to the prompt before extracting the final answer. Across 12 reasoning benchmark datasets, this single prompt drastically improved performance over standard zero-shot baselines—for instance, raising accuracy on the MultiArith math dataset from 17.7% to 78.7% and GSM8K from 10.4% to 40.7% using InstructGPT. This work reveals that LLMs possess untapped, broad zero-shot reasoning abilities that can be unlocked without needing task-specific examples.

***

**ANSWERS:**

**1. What problem does the paper try to solve?**
The paper addresses the limitation that large language models struggle with complex multi-step reasoning tasks ("system-2" tasks) under standard zero-shot settings, and aims to eliminate the need for carefully hand-crafting task-specific few-shot step-by-step examples to elicit reasoning. (Section: 1 Introduction, 2 Background)

**2. What method or idea do the authors propose?**
The authors propose "Zero-shot Chain of Thought" (Zero-shot-CoT). It is a two-stage, task-agnostic prompting method that first appends a trigger phrase (such as "Let's think step by step") to extract a reasoning path from the model, and then appends an answer-extraction prompt to get the final formatted response without using any few-shot exemplars. (Section: 3 Zero-shot Chain of Thought, 3.1 Two-stage prompting)

**3. What data or tests did they use to evaluate it?**
They evaluated the approach on 12 datasets across four task categories:
* **Arithmetic reasoning:** SingleEq, AddSub, MultiArith, AQUA-RAT, GSM8K, SVAMP.
* **Commonsense reasoning:** CommonsenseQA, StrategyQA.
* **Symbolic reasoning:** Last Letter Concatenation, Coin Flip.
* **Logical reasoning:** Date Understanding, Tracking Shuffled Objects.
They tested 17 language models ranging from 0.3B to 540B parameters, including InstructGPT (text-davinci-002) and PaLM (540B). (Section: 4 Experiment - Tasks and datasets, Models)

**4. What are the main results? Include numbers.**
Using InstructGPT (text-davinci-002), Zero-shot-CoT drastically outperformed standard zero-shot prompting on multi-step reasoning tasks:
* **MultiArith:** Accuracy increased from 17.7% to 78.7%.
* **GSM8K:** Increased from 10.4% to 40.7%.
* **AQUA-RAT:** Increased from 22.4% to 33.5%.
* **SVAMP:** Increased from 58.8% to 62.1%.
* **Last Letter Concatenation:** Increased from 0.2% to 57.6%.
* **Coin Flip:** Increased from 12.8% to 91.4%.
* **Date Understanding:** Increased from 49.3% to 67.5%.
* **Tracking Shuffled Objects:** Increased from 31.3% to 52.4%.
With PaLM (540B), Zero-shot-CoT boosted GSM8K accuracy from 12.5% to 43.0% (and up to 70.1% when combined with self-consistency). (Section: 1 Abstract, 4.1 Results, Table 1, Table 2)

**5. What limitations do the authors mention?**
The authors mention several limitations:
* Zero-shot-CoT still underperforms Few-shot-CoT, which uses carefully engineered task-specific examples.
* It does not improve evaluation metrics on commonsense reasoning datasets, where it sometimes outputs multiple choices instead of selecting one.
* It exhibits error patterns such as adding unnecessary steps after finding the correct answer (changing it to an incorrect one) or simply rephrasing the question without reasoning.
* There is a lack of public information regarding the training dataset details of commercial LLMs.
* Prompting inherits and can amplify biases present in the pre-training web data. (Section: 4.1 Results, 4.1 Error Analysis, 5 Training Dataset Details, 5 Limitation and Social Impact)

**6. How much money did it cost to do this research?**
Not stated in the paper. (Section: N/A)