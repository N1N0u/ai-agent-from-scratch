import ollama

MODEL = "qwen2.5:7b"

messages = [
    {
        "role": "system",
        "content": """
        You are a text classifier.
        Classify messages into one of these categories:
        - Technical
        - Business
        - Personal

        Follow the format of the examples.
        """
    },
    {
        "role": "user",
        "content": """
        Examples:

        Message: My Python application has a database error.
        Category: Technical

        Message: I want to increase my company's sales.
        Category: Business

        Message: I am planning a vacation with my family.
        Category: Personal

        Now classify this message:

        Message: I'm going to Russia.
        Category:
        """
    }
]

response = ollama.chat(
    model=MODEL,
    messages=messages,
    options={
        "temperature": 0,
        "num_predict": 50
    }
)

print(response.message.content)