# Offline Customer Support Chatbot using Ollama and Llama 3.2

## Project Overview

This project demonstrates how to build an **offline customer support chatbot** for a fictional e-commerce store called **Chic Boutique** using the **Llama 3.2 (3B)** language model running locally through **Ollama**.

Modern e-commerce platforms receive a large number of customer queries related to:

- Order tracking
- Shipping and delivery time
- Product returns and exchanges
- Payment issues
- Discount codes and promotions

Instead of relying on cloud-based AI services, this project runs the language model **completely offline**. This ensures that **customer data remains private** and never leaves the local system.

The chatbot uses **prompt engineering techniques** to guide the model in generating helpful and professional responses similar to a real customer support agent.

---

# Project Objectives

The main objectives of this project are:

- Deploy an **LLM locally using Ollama**
- Build a **Python chatbot client** that communicates with the model
- Implement **Zero-Shot and One-Shot prompting techniques**
- Evaluate the quality of generated responses
- Compare the performance of different prompting strategies

---

# Technologies Used

This project uses the following tools and technologies:

- **Python** – main programming language used for the chatbot script
- **Ollama** – tool used to run large language models locally
- **Llama 3.2 (3B)** – the open-source language model used for response generation
- **Requests Library** – used to send HTTP requests to the Ollama API
- **HuggingFace Datasets** – used to access the Ubuntu Dialogue Corpus dataset
- **Markdown** – used for documentation and evaluation logs

---

# Key Concepts Used

## Large Language Models (LLMs)

Large Language Models are AI systems trained on massive amounts of text data. They generate human-like responses by predicting the most likely sequence of words based on the prompt provided.

In this project, the **Llama 3.2 (3B)** model is used because it is lightweight enough to run on a local machine while still providing good response quality.

---

## Ollama

Ollama is a tool that simplifies running open-source LLMs locally.

It provides:

- Easy model downloads
- Local model hosting
- REST API access

The chatbot interacts with Ollama through the API endpoint:

```
http://localhost:11434/api/generate
```

---

## Prompt Engineering

Prompt engineering is the practice of designing effective prompts that guide an LLM to produce better responses.

This project compares two prompting techniques.

### Zero-Shot Prompting

The model receives only instructions and the customer query.

Example:

```
Customer Query: "How can I track my order?"
```

The model must generate the response without seeing any examples.

---

### One-Shot Prompting

The prompt contains **one example query-response pair** before the actual query.

Example:

```
Customer Query: "What is your return policy?"
Agent Response: "We offer a 30-day return policy..."

Customer Query: "How can I track my order?"
```

Providing an example helps the model understand the expected response style.

---

# Project Structure

The project follows the required folder structure:

```
project/
│
├── chatbot.py
├── README.md
├── setup.md
├── report.md
│
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
└── eval/
    └── results.md
```

### File Descriptions

**chatbot.py**

The main Python script that:

- loads prompt templates
- inserts customer queries
- sends requests to Ollama
- collects responses
- logs results into a markdown file

---

**prompts/zero_shot_template.txt**

Contains the prompt template used for zero-shot prompting.

---

**prompts/one_shot_template.txt**

Contains the prompt template used for one-shot prompting with an example.

---

**eval/results.md**

Stores all generated responses and evaluation scores.

---

**report.md**

Contains the full analysis comparing zero-shot and one-shot prompting.

---

**setup.md**

Contains instructions to install dependencies and run the project.

---

# How the Chatbot Works

The system workflow is as follows:

1. The Python script loads 20 customer queries.
2. The script loads prompt templates from the `prompts/` directory.
3. Each query is inserted into the prompt.
4. A request is sent to the Ollama API.
5. The Llama 3.2 model generates a response.
6. The response is returned to the Python script.
7. Responses are saved to `eval/results.md`.
8. Responses are manually evaluated using predefined metrics.

---

# Evaluation Methodology

The chatbot responses were evaluated using three metrics.

### Relevance

Measures how well the response answers the customer’s question.

Score range:

1 = irrelevant  
5 = perfectly relevant

---

### Coherence

Measures grammar, readability, and clarity of the response.

Score range:

1 = difficult to understand  
5 = clear and fluent

---

### Helpfulness

Measures whether the response provides useful guidance or actionable steps.

Score range:

1 = not helpful  
5 = very helpful

---

# Results Summary

After evaluating **40 responses (20 queries × 2 prompting methods)**, the results showed that:

| Method | Relevance | Coherence | Helpfulness |
|------|------|------|------|
| Zero-Shot | 4.55 | 5.00 | 3.85 |
| One-Shot | 4.85 | 5.00 | 4.55 |

These results indicate that **one-shot prompting improves response quality**.

---

# Key Observations

- One-shot prompts produce more structured responses.
- Zero-shot responses are sometimes more generic.
- The Llama 3.2 model maintains high coherence even on local hardware.
- Prompt engineering significantly improves the usefulness of responses.

---

# Limitations

This system has some limitations:

- The chatbot cannot access real-time order information.
- Smaller models may generate less detailed responses.
- Local inference can be slower than cloud-based GPU systems.

---

# Future Improvements

Possible improvements include:

- Integrating with a real order tracking system
- Adding retrieval-augmented generation (RAG)
- Using larger language models
- Adding conversation memory for multi-turn interactions

---

# Conclusion

This project demonstrates that it is possible to build a **fully offline customer support chatbot** using open-source tools like Ollama and Llama 3.2.

The experiment also highlights the importance of **prompt engineering**, showing that **one-shot prompting consistently improves the relevance and helpfulness of generated responses**.

Running LLMs locally offers a practical solution for organizations that need **privacy-focused AI systems** without relying on external APIs.