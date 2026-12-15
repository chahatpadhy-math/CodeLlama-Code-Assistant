"""Check that Ollama is running and the required model is available."""
from assistant import CodeLlamaAssistant, OllamaConnectionError

MODEL = "codellama:7b"

try:
    assistant = CodeLlamaAssistant(model=MODEL)
    installed = assistant.check_connection()
    print("Ollama connection: SUCCESS")
    print("Installed models:")
    for name in installed:
        print(" -", name)
    if MODEL in installed:
        print(f"\nRequired model {MODEL}: FOUND")
    else:
        print(f"\nRequired model {MODEL}: NOT FOUND")
        print(f"Run: ollama pull {MODEL}")
except OllamaConnectionError as exc:
    print("Ollama connection: FAILED")
    print(exc)
