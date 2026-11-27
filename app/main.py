import os

from dotenv import load_dotenv
from ollama import Client


# Load environment variables
load_dotenv()

# Read configuration
MODEL = os.getenv("OLLAMA_MODEL")
HOST = os.getenv("OLLAMA_HOST")

# Create Ollama client
client = Client(host=HOST)


def ask_llm(prompt: str) -> str:
    """
    Send a message to the local LLM
    and return its response.
    """

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content


def main():

    print("Local AI Agent - Lesson 01")
    print("--------------------------")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            print("Agent: Goodbye!")
            break

        if not question.strip():
            continue

        try:

            response = ask_llm(question)

            print("\nQwen:", response)
            print()

        except Exception as error:

            print("Error:", error)


if __name__ == "__main__":
    main()
