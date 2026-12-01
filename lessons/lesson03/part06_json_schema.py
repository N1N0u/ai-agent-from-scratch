import json
import ollama

MODEL = "qwen2.5:7b"

schema = {
    "type": "object",
    "properties": {
        "category": {
            "type": "string",
            "enum": ["Technical", "Business", "Personal"]
        },
        "confidence": {
            "type": "number"
        },
        "explanation": {
            "type": "string"
        }
    },
    "required": ["category", "confidence", "explanation"]
}

response = ollama.chat(
    model=MODEL,
    messages=[
        {
            "role": "system",
            "content": "Classify the user's message. Follow the provided JSON structure."
        },
        {
            "role": "user",
            "content": "My Python application crashes when connecting to PostgreSQL."
        }
    ],
    format=schema,
    options={
        "temperature": 0,
        "num_predict": 150
    }
)

result = json.loads(response.message.content)

print(json.dumps(result, indent=4))