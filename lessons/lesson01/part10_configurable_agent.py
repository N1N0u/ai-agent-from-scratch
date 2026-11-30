import ollama

from config import MODEL, SYSTEM_PROMPT


messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]


def ask_llm():
    response = ollama.chat(
        model=MODEL,
        messages=messages
    )

    return response.message.content


def run_agent():
    print(f"AI Agent started using {MODEL}!")
    print("Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Agent stopped.")
            break

        if not user_input:
            continue

        messages.append({
            "role": "user",
            "content": user_input
        })

        try:
            answer = ask_llm()

            messages.append({
                "role": "assistant",
                "content": answer
            })

            print(f"\nAgent: {answer}\n")

        except Exception as error:
            print(f"\nError: {error}\n")


if __name__ == "__main__":
    run_agent()