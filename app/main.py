import os

from app.prompts import (
    SYSTEM_PROMPT,
    PYTHON_EXPERT_PROMPT,
    AI_ENGINEER_PROMPT,
    LINUX_ADMINISTRATOR_PROMPT
)

from dotenv import load_dotenv
from ollama import Client


# Load environment variables
load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL")
HOST = os.getenv("OLLAMA_HOST")

client = Client(HOST)


def ask_llm(prompt, system_prompt= SYSTEM_PROMPT):

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0
        }
    )

    return response.message.content


def main():

    question_count = 0

    print("==============================")
    print("     LOCAL AI ASSISTANT")
    print("==============================")

    # Assistant selection
    print("""
    Select your assistant:

    1. Python Developer
    2. AI Engineer
    3. Linux Administrator
    """)

    while True:

        role = input("Choice: ").strip()

        if role == "1":
            system_prompt = PYTHON_EXPERT_PROMPT
            break

        elif role == "2":
            system_prompt = AI_ENGINEER_PROMPT
            break

        elif role == "3":
            system_prompt = LINUX_ADMINISTRATOR_PROMPT
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")

    print("\nAssistant selected successfully!")
    print("Type 'help' for commands.")
    print("Type 'exit' or 'bye' to quit.\n")

    # Conversation loop
    while True:

        question = input("You: ").strip()

        if not question:
            continue

        if len(question) > 2000:
            print("Question too long. Please enter a shorter question.")
            continue

        if question.lower() in ["exit", "bye"]:

            print("\nAgent: Goodbye!")
            print(f"You asked {question_count} questions.")
            break

        if question.lower() == "help":

            print("""
Available commands:

help      - Display commands
exit/bye  - Close application
""")
            continue

        try:

            response = ask_llm(question, system_prompt)

            question_count += 1

            print("\nAgent:", response)
            print()

        except Exception as error:

            print(f"\nError: {error}\n")


if __name__ == "__main__":
    main()