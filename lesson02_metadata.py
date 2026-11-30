import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL")
HOST = os.getenv("OLLAMA_HOST")

client = Client(host=HOST)


response = client.chat(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": "Explain how an AI agent works in 1 sentence."
        }
    ]
)

print("LLM Response:")
print(response.message.content)

print("\nResponse Information:")
print("Model:", response.model)
print("Input tokens:", response.prompt_eval_count)
print("Output tokens:", response.eval_count)

total_tokens = (
    response.prompt_eval_count
    + response.eval_count
)

print("Total tokens:", total_tokens)