import ollama

MODEL = "qwen2.5:7b"

messages = []


def ask_llm(user_message):
    messages.append({
        "role": "user",
        "content": user_message
    })

    response = ollama.chat(
        model=MODEL,
        messages=messages
    )

    assistant_message = response.message.content

    messages.append({
        "role": "assistant",
        "content": assistant_message
    })

    return assistant_message


def run_agent():
    print("AI Agent with conversation history")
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