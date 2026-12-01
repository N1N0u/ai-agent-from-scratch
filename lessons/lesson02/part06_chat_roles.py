import ollama

MODEL = "qwen2.5:7b"

messages = [
    {
        "role": "system",
        "content": "You are a Python tutor. Explain concepts simply in 1 to 2 sentences."
    },
    {
        "role": "user",
        "content": "What is a Python variable?"
    }
]

response = ollama.chat(
    model=MODEL,
    messages=messages,
    options={
        "temperature": 0,
        "num_predict": 80
    }
)
print("system:")
print(messages[0]["content"])

print("user:")
print(messages[1]["content"])

print("Assistant:")
print(response.message.content)

print("\nToken information:")
print("Prompt tokens:", response.prompt_eval_count)
print("Generated tokens:", response.eval_count)