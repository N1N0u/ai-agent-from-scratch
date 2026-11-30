import ollama

MODEL = "qwen2.5:7b"

SYSTEM_PROMPT = """
You are a helpful AI assistant.

Rules:
1. Answer clearly and simply in 1 sentence.
"""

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
    print("Basic AI Agent started!")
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