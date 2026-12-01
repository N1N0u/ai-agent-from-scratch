import requests

MODEL = "qwen2.5:7b"
OLLAMA_URL = "http://localhost:11434/api/generate"

texts = [
    "Hi",
    "Hello",
    "Hello there",
    "Hello there, how are you?",
    "I am learning Python programming.",
    "I am learning Python programming to build AI agents."
]

for text in texts:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": text,
            "stream": False,
            "options": {
                "num_predict": 1
            }
        }
    )

    response.raise_for_status()
    data = response.json()

    print(f"\nText: {text}")
    print(f"Prompt tokens: {data['prompt_eval_count']}")