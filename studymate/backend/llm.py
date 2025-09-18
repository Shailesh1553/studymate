import requests
import json
from config import settings

def query_ollama(prompt, model=settings.OLLAMA_MODEL, stream=False):
    """Send prompt to Ollama's local API"""
    try:
        payload = {
            "model": model, 
            "prompt": prompt, 
            "stream": stream,
            "options": {
                "temperature": 0.1,
                "top_p": 0.9
            }
        }
        response = requests.post(
            settings.OLLAMA_API_URL, 
            json=payload, 
            stream=stream,
            timeout=60
        )
        response.raise_for_status()

        if not stream:
            return response.json().get("response", "")

        # Handle streaming response
        full_response = ""
        for line in response.iter_lines():
            if line:
                try:
                    decoded_line = line.decode('utf-8')
                    if decoded_line.strip():
                        data = json.loads(decoded_line)
                        if "response" in data:
                            full_response += data["response"]
                            if data.get("done", False):
                                break
                except (json.JSONDecodeError, UnicodeDecodeError) as e:
                    print(f"Error processing stream line: {e}")
                    continue
        return full_response
    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        return "Sorry, I'm having trouble connecting to the AI service. Please check if Ollama is running."