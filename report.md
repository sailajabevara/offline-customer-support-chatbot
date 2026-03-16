# Offline Customer Support Chatbot Evaluation Report

## 1. Introduction

The goal of this project was to evaluate the feasibility of building an offline customer support chatbot for an e-commerce platform using a locally deployed Large Language Model (LLM). The chatbot was implemented using Ollama to run the Llama 3.2 (3B) model locally on a personal computer.

Running LLMs locally provides several advantages for organizations that handle sensitive customer data. Unlike cloud-based AI services, a local deployment ensures that customer information never leaves the organization’s infrastructure. This improves data privacy and helps companies comply with data protection regulations.

This project also investigates the effect of prompt engineering techniques, specifically comparing:

- Zero-Shot Prompting  
- One-Shot Prompting  

The objective was to determine which prompting method produces more relevant, coherent, and helpful responses for customer support queries.

---

## 2. Methodology

### Dataset Source

Customer queries were inspired by the Ubuntu Dialogue Corpus, a publicly available dataset containing technical support conversations. Since the dataset focuses on Linux technical support, the queries were adapted to fit an e-commerce context such as:

- Order tracking  
- Shipping inquiries  
- Returns and exchanges  
- Payment issues  
- Discount codes  

A total of **20 customer queries** were selected and rewritten to simulate common questions that customers might ask in an online store.

---

### Prompt Engineering

Two prompting techniques were implemented.

#### Zero-Shot Prompting

In this method, the model receives only instructions and the user query. No example responses are provided. The model must generate an answer based solely on its understanding of the instructions.

#### One-Shot Prompting

In this method, the prompt contains one example query-response pair before the actual customer query. This example helps guide the model toward the desired tone, structure, and style of the response.

---

### System Architecture

The chatbot system works as follows:

1. A Python script (`chatbot.py`) loads customer queries.
2. Prompt templates are loaded from the `prompts/` directory.
3. The script inserts the query into the prompt template.
4. A POST request is sent to the Ollama API at:

```
http://localhost:11434/api/generate
```

5. The Llama 3.2 model generates a response.
6. The response is returned to the Python script.
7. Responses are logged into `eval/results.md`.
8. Each response is manually evaluated using predefined metrics.

---

### Evaluation Metrics

Each generated response was evaluated using three metrics on a **1–5 scale**.

**Relevance**  
Measures how well the response answers the customer's question.

**Coherence**  
Measures grammar, clarity, and readability of the response.

**Helpfulness**  
Measures whether the response provides useful guidance or actionable information.

---

## 3. Results

After evaluating all **40 responses (20 queries × 2 prompting methods)**, the average scores were calculated.

| Method | Relevance | Coherence | Helpfulness |
|------|------|------|------|
| Zero-Shot | 4.55 | 5.00 | 3.85 |
| One-Shot | 4.85 | 5.00 | 4.55 |

These results show that **One-Shot prompting consistently performed better**, especially in terms of helpfulness and relevance.

---

## 4. Analysis

The experiment revealed several insights about prompt engineering.

First, **Zero-Shot prompting** produced generally correct responses, but the answers were sometimes generic and lacked detailed guidance. In several cases, the responses simply suggested contacting customer support rather than giving step-by-step instructions.

In contrast, **One-Shot prompting** produced more structured and informative answers. Because the model was shown an example of the expected response format, it tended to mimic that structure and provide clearer instructions.

Another observation was that both prompting methods maintained very high coherence. This indicates that the Llama 3.2 model can generate grammatically correct and readable responses even when running locally on limited hardware.

However, the model occasionally **hallucinates store policies** or assumes information that was not provided in the prompt.

Overall, the experiment demonstrates that **prompt engineering significantly improves LLM performance**, even for smaller models like Llama 3.2 (3B).

---

## 5. Conclusion and Limitations

This project successfully demonstrated that a fully offline customer support chatbot can be built using open-source tools such as **Ollama and Llama 3.2**.

Running LLMs locally offers several advantages:

- Customer data remains private and secure  
- No dependency on external APIs  
- No usage costs for AI inference  
- Full control over model deployment  

However, this approach also has limitations:

- Local inference is slower compared to cloud GPU systems  
- Smaller models have limited knowledge and reasoning capabilities  
- The chatbot cannot access real-time data such as order databases  
- The model may occasionally generate inaccurate responses  

Future improvements could include:

- Integrating the chatbot with an order tracking database  
- Adding Retrieval-Augmented Generation (RAG) for accurate information retrieval  
- Testing larger models such as Llama 3.1 8B or Mistral  
- Adding multi-turn conversation support

Overall, the results indicate that **local LLM deployment combined with effective prompt engineering can provide a practical and privacy-preserving solution for automated customer support systems.**