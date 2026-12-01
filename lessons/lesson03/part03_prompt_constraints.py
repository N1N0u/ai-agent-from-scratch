import ollama

MODEL = "qwen2.5:7b"

messages = [
    {
        "role": "system",
        "content": """
        You are a Python programming instructor.
        Follow the user's instructions exactly.
        """
    },
    {
        "role": "user",
        "content": """
        Explain Python lists.

        Requirements:
        - Use simple English.
        - Maximum 80 words.
        - Include exactly 3 important points.
        - Include one short Python code example.
        """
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