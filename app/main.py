import os

from dotenv import load_dotenv
from ollama import Client


load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL")
HOST = os.getenv("OLLAMA_HOST")

client = Client(host=HOST)


def ask_llm(prompt: str) -> str:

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

    question_count = 0
    print("==============================")
    print("     LOCAL AI ASSISTANT")
    print("==============================")

    print("Type 'exit' or 'bye' to quit.\n")

    while True:

        question = input("You: ").strip()

        if len(question) > 2000:
            print("Question too long. Please enter a shorter question.")
            continue

        # Exit condition
        if question.lower() == "exit" or question.lower() == "bye":

            print("Agent: Goodbye!")
            print(f"You asked {question_count} questions.")
            break

        if question.lower() == "help":
        
                    print("""Available commands:

                    help  - Display commands
                    exit/bye  - Close application """)
                    continue

        # Ignore empty messages
        if not question:

            continue

        try:

            response = ask_llm(question)
            question_count+=1
            print("\nQwen:", response)
            print()

        except Exception as error:

            print(f"\nError: {error}\n")


if __name__ == "__main__":
    main()