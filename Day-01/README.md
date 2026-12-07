# Groq and Ollama LLM Python Projects

## Project Overview

This repository contains Python programs demonstrating how to work with Large Language Models (LLMs) using Groq and Ollama. It includes API-based interaction, chat responses, message prompting, environment setup, and Windows PowerShell installation guidance.

## Project Files

### 1. `1_groq_demo.py`
- Demonstrates a basic Groq LLM example using Python.
- Shows how to connect to a Groq model and generate a response.
- Introduces basic LLM interaction.

### 2. `2_groq_message_response.py`
- Demonstrates sending multiple messages to a Groq model.
- Uses a system instruction to guide the model's responses.
- Shows two independent prompt calls for Python list and dictionary explanations.

### 3. `3_groq_chat.py`
- Demonstrates chat interaction with a Groq model.
- Shows how to send messages and receive AI-generated responses.

### 4. `request_api.py`
- Demonstrates making an API request using Python.
- Sends a request to an API and processes the response.

### 5. `venv setup.txt`
- Contains instructions for setting up a Python virtual environment.
- Helps install and manage project dependencies.

### 6. `ollama windows powershell guide.md`
- Provides instructions for setting up Ollama on Windows.
- Explains how to use Ollama through Windows PowerShell.

## Technologies Used

- Python
- Groq API
- Ollama
- Large Language Models (LLMs)
- Windows PowerShell
- Python Virtual Environment

## Requirements

- Python installed on Windows
- Internet connection for Groq API access
- Groq API key for Groq-based programs
- Ollama installed for local model execution

## Setup Instructions

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd YOUR_PROJECT_FOLDER
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install Required Packages

Install the packages required by the individual Python programs.

For example:

```bash
pip install llm
```

### Step 6: Configure the Groq API Key

Set your API key securely as an environment variable. Do not upload your API key to GitHub.

## Running the Programs

Run the required Python file using:

```bash
python 1_groq_demo.py
```

```bash
python 2_groq_message_response.py
```

```bash
python 3_groq_chat.py
```

```bash
python request_api.py
```

## Learning Outcomes

- Understanding Large Language Models.
- Connecting Python applications with Groq.
- Sending prompts and receiving AI-generated responses.
- Understanding API requests.
- Creating and activating Python virtual environments.
- Learning to run local LLMs using Ollama.

## Conclusion

This project provides practical experience with Groq API integration, Python-based LLM applications, and local LLM setup using Ollama. It helps understand how AI models can be accessed and used through Python programs.
