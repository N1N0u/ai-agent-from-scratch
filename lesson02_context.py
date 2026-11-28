from email import message
import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL")
HOST = os.getenv("OLLAMA_HOST")

client = Client(host=HOST)

messages = [
    {
        "role": "system",
        "content": "You are a helpful Python programming assistant, you answer every question in only one sentence."
    }
]

questions = [
    "What is Python in 1",
    "What is a Python function?",
    "What is the difference between a list and a tuple?"
]

for question in questions:

    # Send only the system prompt and current question
    current_messages = [
        {
            "role": "system",
            "content": "You are a helpful Python programming assistantin 1 sentence."
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = client.chat(
        model=MODEL,
        messages=current_messages,
        options={
            "temperature": 0
        }
    )

    answer = response.message.content

    print("\nUser:", question)
    print("Assistant:", answer)

    print("\nToken information:")
    print("Input tokens:", response.prompt_eval_count)
    print("Output tokens:", response.eval_count)
    print("-" * 40)