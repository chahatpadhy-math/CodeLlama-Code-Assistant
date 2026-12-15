"""Ollama-based CodeLlama assistant and reusable coding functions."""
import requests
from prompts import PROMPT_TEMPLATES

OLLAMA_URL = "http://localhost:11434"


class OllamaConnectionError(RuntimeError):
    """Raised when the local Ollama service cannot be reached."""


class CodeLlamaAssistant:
    def __init__(self, model="codellama:7b", base_url=OLLAMA_URL):
        self.model = model
        self.base_url = base_url.rstrip("/")

    def check_connection(self):
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            response.raise_for_status()
            models = response.json().get("models", [])
            return [item.get("name", "") for item in models]
        except requests.RequestException as exc:
            raise OllamaConnectionError(
                "Cannot connect to Ollama. Open a terminal and run `ollama serve` "
                "if Ollama is not already running, then try again."
            ) from exc

    def run(self, task, user_input):
        if task not in PROMPT_TEMPLATES:
            raise ValueError(f"Unknown task: {task}")
        self.check_connection()
        prompt = PROMPT_TEMPLATES[task].format(user_input=user_input)
        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={"model": self.model, "prompt": prompt, "stream": False},
                timeout=600,
            )
            response.raise_for_status()
            result = response.json().get("response", "").strip()
            if not result:
                raise RuntimeError("The model returned an empty response.")
            return result
        except requests.ConnectionError as exc:
            raise OllamaConnectionError("Ollama became unavailable during generation.") from exc
        except requests.HTTPError as exc:
            detail = ""
            try:
                detail = response.json().get("error", "")
            except Exception:
                pass
            if "not found" in detail.lower() or response.status_code == 404:
                raise RuntimeError(
                    f"Model '{self.model}' was not found. Run: ollama pull {self.model}"
                ) from exc
            raise RuntimeError(f"Ollama request failed: {detail or response.status_code}") from exc

    def generate_code(self, prompt):
        return self.run("Generate Code", prompt)

    def explain_code(self, code):
        return self.run("Explain Code", code)

    def debug_code(self, code_or_error):
        return self.run("Debug Code", code_or_error)

    def optimize_code(self, code):
        return self.run("Optimize Code", code)
