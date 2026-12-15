# CodeLlama + Ollama Code Assistant

A local coding assistant built with **CodeLlama**, **Ollama**, Python, and Streamlit.
It supports code generation, code explanation, debugging, and code optimization.

## Assignment coverage

### Part 1 — Working with CodeLlama & Ollama
- Task 1: Install Ollama, pull `codellama:7b`, and verify the model.
- Task 2: `assistant.py` sends prompts to Ollama's local generate endpoint.
- Task 3: Reusable methods provide code generation, explanation, debugging, and optimization.

### Part 2 — Building CodeLlama Application
- Task 4: `app.py` provides a Streamlit text area, task dropdown, and clear model response.
- Task 5: `prompts.py` contains separate structured templates for each task type.

## Requirements
- Windows, macOS, or Linux
- Python 3.10 or newer
- Ollama installed and running
- CodeLlama model downloaded

## Setup (Windows PowerShell)

Open this folder in VS Code. Open Terminal > New Terminal and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in the current terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## Install and verify CodeLlama

Install Ollama from https://ollama.com/download and open it.
Then run:

```powershell
ollama pull codellama:7b
ollama list
ollama run codellama:7b
```

At the model prompt, type:

```text
Write a Python function to check whether a number is prime.
```

Exit the model chat with `/bye`.

Check the Python connection:

```powershell
python test_connection.py
```

Ollama normally listens at `http://localhost:11434`.

## Run the Streamlit application

```powershell
streamlit run app.py
```

Streamlit will display a local URL, usually `http://localhost:8501`.
Open it in your browser.

## Test all four app tasks

1. **Generate Code** — `Write a Python function to check whether a number is prime.`
2. **Explain Code** — paste:
   ```python
   def square(x):
       return x * x
   ```
3. **Debug Code** — paste:
   ```python
   numbers = [1, 2, 3]
   print(numbers[3])
   ```
   Ask it to identify and fix the error.
4. **Optimize Code** — paste a working Python loop or function and ask for a more readable or efficient version.

## Hardware note

`codellama:7b` is a relatively large model. On a computer with 8 GB RAM, generation may be slow or the model may fail to load if other applications use too much memory. Close unnecessary applications. If the 7B model cannot run, you can temporarily test the app with a smaller model already installed in Ollama by changing the model name in the Streamlit sidebar. For assignment submission, follow the required `codellama:7b` model instruction.

## Troubleshooting

- **Connection refused:** Open Ollama. If required, run `ollama serve` in another terminal.
- **Model not found:** Run `ollama pull codellama:7b`.
- **Python package missing:** Activate `venv`, then run `pip install -r requirements.txt`.
- **PowerShell activation blocked:** Use the process-scoped execution policy command in Setup.
- **Slow response:** 7B models can take time, especially on CPU.

## Files

- `app.py` — Streamlit interface
- `assistant.py` — Ollama connection and assistant functions
- `prompts.py` — prompt templates
- `test_connection.py` — connection/model verification
- `requirements.txt` — Python dependencies
