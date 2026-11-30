import os
from dotenv import load_dotenv
from ollama import Client
from lesson02_streaming_utils import stream_response
load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL")
HOST = os.getenv("OLLAMA_HOST")

client = Client(host=HOST)
messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Explain concepts clearly in one sentence."
        }
]

print ("""Welcome to the AI assistant. 
Type your questions below (type 'exit' to quit, clear to delete history):""")

while True:
    question = input("You: ").strip()

    if not question:
        continue

    if question.lower()=="exit":
        break

    if question.lower()=="clear":
        messages=[]
        messages.append({
            "role": "system",
            "content": "You are a helpful AI assistant. Explain concepts clearly in one sentence."
        })
        print("Conversation history cleared.")
        continue
    
    messages.append({
        "role": "user",
        "content": question
    })


    #print("Assistant: ", end="", flush=True)

    stream = client.chat(
        model=MODEL,
        messages=messages,
        stream=True,
        options={
            "temperature": 0.7
        }
    )
    

    full_response = stream_response(stream)

    messages.append({
            "role": "assistant",
            "content": full_response
        })
    print("\n\nStreaming completed.")

    print("\nComplete response:")
    print(full_response)