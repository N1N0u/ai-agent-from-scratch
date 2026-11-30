import ollama

MODEL = "qwen2.5:7b"


def ask_llm(user_message):
    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    return response.message.content


def run_agent():
    print("AI Agent started!")
    print("Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Agent stopped.")
            break

        answer = ask_llm(user_input)

        print(f"\nAgent: {answer}\n")


if __name__ == "__main__":
    run_agent()