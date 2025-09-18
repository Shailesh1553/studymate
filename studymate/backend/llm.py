# backend/llm.py

import requests
from config import settings

def query_ollama(prompt, model=settings.OLLAMA_MODEL, stream=False):
    """Send prompt to Ollama's local API"""
    payload = {"model": model, "prompt": prompt, "stream": stream}
    response = requests.post(settings.OLLAMA_API_URL, json=payload, stream=stream)

    if not stream:
        return response.json().get("response", "")

    # Handle streaming response
    full_response = ""
    for line in response.iter_lines():
        if line:
            try:
                data = eval(line.decode("utf-8"))
                if "response" in data:
                    full_response += data["response"]
            except Exception:
                pass
    return full_response
