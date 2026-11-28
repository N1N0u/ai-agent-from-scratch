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
    "content": "You are a Linux administrator always explain concepts using one sentence."
},
    {
        "role": "user",
        "content": "What is object-oriented programming?"
    }
]

response = client.chat(
    model=MODEL,
    messages=messages,
   
    options={
        "temperature": 0
    }
)

answer = response.message.content

messages.append({
    "role": "assistant",
    "content": answer
})

# Display the complete conversation

for message in messages:

    print(f"\nROLE: {message['role'].upper()}")
    print("CONTENT:")
    print(message["content"])

print("\nInput tokens:", response.prompt_eval_count)
print("Output tokens:", response.eval_count)