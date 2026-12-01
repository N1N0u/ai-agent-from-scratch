import json
import ollama

MODEL = "qwen2.5:7b"

messages = [
    {
        "role": "system",
        "content": """
        You are a text classification assistant.
        Return your answer as JSON with these fields:
        - category
        - confidence
        - explanation

        Do not include Markdown or extra text.
        """
    },
    {
        "role": "user",
        "content": "Classify this message: I'm going to Russia."
    }
]

response = ollama.chat(
    model=MODEL,
    messages=messages,
    format="json",
    options={
        "temperature": 0,
        "num_predict": 150
    }
)

result = json.loads(response.message.content)

print("Category:", result["category"])
print("Confidence:", result["confidence"])
print("Explanation:", result["explanation"])