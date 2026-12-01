import ollama

MODEL = "qwen2.5:7b"

messages = [
    {
        "role": "system",
        "content": "You are a Python instructor. Always explain concepts simply, using practical examples."
    },
    {
        "role": "user",
        "content": "What is a Python function?"
    }
]

response = ollama.chat(
    model=MODEL,
    messages=messages,
    options={
        "temperature": 0,
        "num_predict": 150
    }
)

print(response.message.content)