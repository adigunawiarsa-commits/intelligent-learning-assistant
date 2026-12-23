"""Kontrak provider: generate(system, history, message) -> str."""
from typing import Protocol
import config

class Provider(Protocol):
    def generate(self, system: str, history: list, message: str) -> str: ...

class OllamaProvider:
    def generate(self, system, history, message):
        import requests
        r = requests.post(config.OLLAMA_URL + "/api/chat",
            json={"model":config.OLLAMA_MODEL,"stream":False,
                  "messages":[{"role":"system","content":system}, *history,
                              {"role":"user","content":message}],
                  "options":{"num_predict":400}}, timeout=(5,180))
        r.raise_for_status()
        return r.json()["message"]["content"]

class GeminiProvider:
    def generate(self, system, history, message):
        if not config.GEMINI_API_KEY or not config.GEMINI_MODEL:
            raise ValueError("Isi GEMINI_API_KEY dan GEMINI_MODEL di .env")
        from google import genai
        from google.genai import types
        client = genai.Client(api_key=config.GEMINI_API_KEY)
        contents = [types.Content(role="model" if m["role"]=="assistant" else "user",
                    parts=[types.Part.from_text(text=m["content"])]) for m in history]
        contents.append(types.Content(role="user",parts=[types.Part.from_text(text=message)]))
        response = client.models.generate_content(model=config.GEMINI_MODEL,contents=contents,
                    config=types.GenerateContentConfig(system_instruction=system,max_output_tokens=600))
        return response.text or ""

PROVIDERS = {"ollama": OllamaProvider, "gemini": GeminiProvider}

def get_provider(name):
    if name not in PROVIDERS:
        raise ValueError("Provider tidak tersedia.")
    return PROVIDERS[name]()
