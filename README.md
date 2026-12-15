# CodeLlama + Ollama Code Assistant

## Project Overview

A local AI-powered coding assistant built using CodeLlama, Ollama, Python, and Streamlit.

The application helps users perform four major coding tasks:

1. Code Generation
2. Code Explanation
3. Code Debugging
4. Code Optimization

The project uses a locally running CodeLlama model through Ollama, avoiding paid API dependencies.

## Technologies Used

- Python
- CodeLlama 7B
- Ollama
- Streamlit
- Requests
- VS Code

## Project Features

### 1. Code Generation
Generates Python code based on user instructions.

### 2. Code Explanation
Explains Python code in simple language.

### 3. Code Debugging
Identifies errors and suggests corrected code.

### 4. Code Optimization
Improves code readability and efficiency.

## Project Structure

```text
CodeLlama_Ollama_Assignment/
│
├── app.py
├── assistant.py
├── prompts.py
├── test_connection.py
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

Note: The virtual environment and Git internal files are not included in the GitHub submission.

## Requirements

- Python 3.10 or newer
- Ollama installed
- CodeLlama model downloaded
- VS Code (recommended)

## Installation and Setup

### Step 1: Create a virtual environment

```powershell
python -m venv venv
```

### Step 2: Activate the environment

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Install CodeLlama

Install Ollama from:

https://ollama.com/download

Download the model:

```powershell
ollama pull codellama:7b
```

Verify the model:

```powershell
ollama list
```

### Step 5: Test Ollama connection

```powershell
python test_connection.py
```

## Run the Application

Start the Streamlit application:

```powershell
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

http://localhost:8501

Ensure Ollama is running before using the application.

## Testing and Validation

All four application features have been tested successfully.

| Test Case | Expected Result | Status |
|---|---|---|
| Code Generation | Generates code | PASS |
| Code Explanation | Explains code | PASS |
| Code Debugging | Identifies and fixes errors | PASS |
| Code Optimization | Improves code | PASS |

**Overall Testing Result: All four test cases passed successfully.**

## Hardware Considerations

CodeLlama 7B requires sufficient system memory.

On computers with 8 GB RAM, responses may take longer. Close unnecessary applications to improve performance.

## Troubleshooting

**1. Ollama connection error**

Make sure Ollama is running. If necessary, execute:

```powershell
ollama serve
```

**2. Model not found**

```powershell
ollama pull codellama:7b
```

**3. Missing Python dependencies**

```powershell
pip install -r requirements.txt
```

**4. Slow response**

CodeLlama 7B can take time to generate responses, especially on CPU-based systems.

## Conclusion

The CodeLlama + Ollama Code Assistant successfully demonstrates the use of locally hosted Large Language Models for coding assistance.

The application implements and successfully tests code generation, explanation, debugging, and optimization using Python, Ollama, and Streamlit.

This project demonstrates practical knowledge of Generative AI, prompt engineering, local LLM integration, and application development.