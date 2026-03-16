import requests
import json

# Ollama API configuration
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


# Function to query Ollama
def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()

        data = response.json()
        return data.get("response", "").strip()

    except requests.exceptions.RequestException as e:
        return f"Error contacting Ollama: {e}"


# Function to load prompt templates
def load_template(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def main():

    # Load prompt templates
    zero_shot_template = load_template("prompts/zero_shot_template.txt")
    one_shot_template = load_template("prompts/one_shot_template.txt")

    # 20 adapted e-commerce queries
    queries = [
        "How can I track my order?",
        "My discount code is not working at checkout.",
        "How long does shipping take?",
        "Can I cancel my order after placing it?",
        "I received a damaged product. What should I do?",
        "How do I return an item?",
        "Where can I see my order history?",
        "Do you offer international shipping?",
        "Can I change my delivery address?",
        "My payment failed but money was deducted.",
        "How do I apply a promo code?",
        "When will my order be delivered?",
        "I haven't received my order confirmation email.",
        "Can I exchange my product for another size?",
        "Do you offer refunds or store credit?",
        "Why was my order cancelled?",
        "How do I contact customer support?",
        "Can I track multiple orders together?",
        "What payment methods do you accept?",
        "Is there free shipping for large orders?"
    ]

    # Open results file
    with open("eval/results.md", "w", encoding="utf-8") as results_file:

        # Markdown table header
        results_file.write("| Query # | Customer Query | Prompting Method | Response | Relevance | Coherence | Helpfulness |\n")
        results_file.write("|--------|---------------|-----------------|----------|----------|----------|-------------|\n")

        # Loop through queries
        for i, query in enumerate(queries, start=1):

            print(f"Processing Query {i}...")

            # Zero-shot prompt
            zero_prompt = zero_shot_template.replace("{query}", query)
            zero_response = query_ollama(zero_prompt)

            # One-shot prompt
            one_prompt = one_shot_template.replace("{query}", query)
            one_response = query_ollama(one_prompt)

            # Write results
            results_file.write(f"| {i} | {query} | Zero-Shot | {zero_response} |  |  |  |\n")
            results_file.write(f"| {i} | {query} | One-Shot | {one_response} |  |  |  |\n")

    print("Evaluation completed. Results saved in eval/results.md")


if __name__ == "__main__":
    main()