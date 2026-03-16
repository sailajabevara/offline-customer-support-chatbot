## Setup Instructions

This document explains how to set up and run the Offline Customer Support Chatbot using Ollama and Llama 3.2.

# 1. Install Ollama

First, install Ollama on your system.

Download it from the official website:

https://ollama.com

Follow the installation instructions for your operating system (Windows, macOS, or Linux).

After installation, verify that Ollama is installed correctly by running:

ollama --version

If the version number appears, Ollama is installed successfully.

# 2. Download the Llama 3.2 Model

Next, download the Llama 3.2 model using the following command:

ollama pull llama3.2:3b

The model size is approximately 2GB, so the download may take several minutes depending on your internet connection.

# 3. Test the Model (Optional)

You can verify that the model works by running:

ollama run llama3.2:3b

Type a message to interact with the model.

To exit the interactive mode, type:

/bye
# 4. Clone or Download the Project

Clone the GitHub repository or download the project files.

# Example:

git clone <repository-url>
```bash 
cd offline-customer-support-chatbot
```
# 5. Create a Python Virtual Environment

Navigate to the project directory and create a virtual environment.
```bash
python -m venv venv
```
Activate the virtual environment.

Windows (Git Bash):
```bash

source venv/Scripts/activate
```
Windows (Command Prompt):
```bash
venv\Scripts\activate
```
Linux / macOS:
```bash
source venv/bin/activate
```
# 6. Install Required Python Libraries

Install the required dependencies:
```bash
pip install requests datasets
```
These libraries are used to communicate with the Ollama API and process datasets.

# 7. Run the Chatbot Script

Make sure Ollama is running and the model is available.

Then run the chatbot script:

python chatbot.py

The script will:

Load customer queries

Generate responses using Zero-Shot and One-Shot prompts

Send requests to the Ollama API

Save the generated responses to:

eval/results.md
# 8. View Evaluation Results

After the script finishes execution, open the results file:

eval/results.md

This file contains:

Customer queries

Model responses

Prompting method used

Manual evaluation scores

# Project Structure
offline-customer-support-chatbot
│
├── chatbot.py
├── README.md
├── setup.md
├── report.md
│
├── prompts
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
└── eval
    └── results.md
Requirements

Python 3.8 or higher

Ollama installed

Internet connection (only required for downloading the model initially)

Approximately 8GB RAM recommended for running the model smoothly