import os
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL")
HOST = os.getenv("OLLAMA_HOST")

client = Client(host=HOST)

prompt = "Give me one creative idea for a Python AI project in 1 sentence"

top_p_values = [0.1, 0.3, 0.5, 0.9, 1.0]
#temperatures = [0, 0.3, 0.7, 1.0, 1.5]

for temperature in top_p_values:

    #print(f"\nTemperature: {temperature}")
    print(f"\nTop P: {temperature}")

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
         options={
            "temperature": 0.7,
            "top_p": temperature
        }
    )

    print(response.message.content)
    print("Output tokens:", response.eval_count)
    print("-" * 50)