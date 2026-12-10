### **Paper Summary (in simple words)**
Large Language Models (LLMs) like GPT-3 often struggle with complex math or logic problems when asked directly. Previously, researchers fixed this by providing step-by-step examples for every specific task (called *Few-shot Chain-of-Thought*). 

This paper discovers that LLMs are actually already capable of step-by-step reasoning on their own without needing any task-specific examples. By simply adding the phrase **"Let’s think step by step"** to a prompt, the model automatically breaks down complex problems into logical steps and gets far more answers correct.

---

### **Answers to Your Questions**

#### **1. What problem does the paper try to solve?**
Large language models struggle with "System-2" tasks—problems requiring multi-step reasoning, such as word math problems or logic puzzles. Existing solutions required humans to write customized, step-by-step examples for every new type of problem (Few-shot CoT), which is time-consuming and prompt-sensitive. The authors aimed to unlock multi-step reasoning in a **zero-shot** manner (without providing any worked-out examples).

---

#### **2. What method or idea do the authors propose?**
They propose **Zero-shot-CoT** (Zero-shot Chain of Thought), a simple two-stage prompting method:

1. **Reasoning Extraction (1st Prompt):** They append a trigger phrase like `"Let's think step by step"` after the question. This encourages the model to output its thought process first.
2. **Answer Extraction (2nd Prompt):** They take the question and the model's generated reasoning, append a phrase like `"Therefore, the answer is"`, and prompt the model again to extract the concise final answer.

---

#### **3. What data or tests did they use to evaluate it?**
They evaluated the method on **12 benchmark datasets** across 4 reasoning categories using **17 different language models** (including InstructGPT `text-davinci-002` and PaLM 540B):

* **Arithmetic:** MultiArith, GSM8K, AQUA-RAT, SVAMP, SingleEq, AddSub.
* **Commonsense Reasoning:** CommonsenseQA, StrategyQA.
* **Symbolic Reasoning:** Last Letter Concatenation, Coin Flip.
* **Other Logical Reasoning:** Date Understanding, Tracking Shuffled Objects.

---

#### **4. What are the main results? Include numbers.**
Adding `"Let's think step by step"` massively improved performance across complex reasoning tasks compared to standard zero-shot prompting:

* **MultiArith:** Accuracy jumped from **17.7%** $\rightarrow$ **78.7%** (InstructGPT) and **25.5%** $\rightarrow$ **66.1%** (PaLM 540B).
* **GSM8K (Math):** Accuracy jumped from **10.4%** $\rightarrow$ **40.7%** (InstructGPT) and **12.5%** $\rightarrow$ **43.0%** (PaLM 540B).
* **Coin Flip (Symbolic):** Accuracy jumped from **12.8%** $\rightarrow$ **91.4%**.
* **Last Letter Concatenation (Symbolic):** Accuracy jumped from **0.2%** $\rightarrow$ **57.6%**.

*Note:* While Zero-shot-CoT performs slightly below Few-shot-CoT (which uses hand-crafted examples), it frequently outperforms standard few-shot prompting (without step-by-step explanations).

---

#### **5. What limitations do the authors mention?**
* **Underperforms Few-shot-CoT:** Hand-crafted, task-specific examples still yield higher accuracy.
* **Requires Large Models:** The reasoning ability only emerges in large models (typically over 100B parameters). On smaller models (e.g., GPT-2, OPT-13B), the prompt does not improve performance.
* **Limited Impact on Commonsense Tasks:** It provided little to no score improvement on tasks like CommonsenseQA, where models often failed to narrow their choices down to a single option.
* **Error Patterns:** The model sometimes generates extra unnecessary steps after reaching the correct answer (changing its answer to an incorrect one) or simply rephrases the input question instead of reasoning.
* **Lack of Dataset Details:** Training dataset details for proprietary models like OpenAI’s GPT models are not publicly disclosed.

---

#### **6. How much money did it cost to do this research?**
The paper **does not state a total monetary dollar cost**. However, it details the compute resources used:
* OpenAI APIs (for GPT-3 and InstructGPT models).
* Cloud computing infrastructure, including:
  * Cloud V100 GPU instances.
  * Cloud A100 $\times$ 8 GPU (60GB) instances (for T0 and OPT models).
  * Cloud A100 $\times$ 1 GPU (60GB) instances (for GPT-J, GPT-Neo, and GPT-2).