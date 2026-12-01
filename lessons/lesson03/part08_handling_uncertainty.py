import ollama

MODEL = "qwen2.5:7b"

messages = [
    {
        "role": "system",
        "content": """
        You are a technical assistant.

        Rules:
        - Answer using reliable information.
        - Never invent facts, APIs, or functions.
        - If you are unsure, explicitly say so.
        - If you don't know the answer, say:
          "I don't have enough information to answer confidently."
        """
    },
    {
        "role": "user",
        "content": """
        Explain the Python function
        `ollama.create_unicorn_model()`.

        What does it do?
        Show me an example.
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