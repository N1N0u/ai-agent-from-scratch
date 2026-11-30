import ollama

MODEL = "qwen2.5:7b"

messages = []


def check_user_input(user_input):
    if not user_input.strip():
        print("Please enter a valid input.")
        return False

    elif len(user_input) > 100:
        print("Input is too long. Please enter a shorter message.")
        return False

    return True


while True:
    user_input = input("You: ")

    if user_input.lower().strip() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

    if not check_user_input(user_input):
        continue

    messages.append({
        "role": "user",
        "content": user_input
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

    print(f"AI: {assistant_message}")