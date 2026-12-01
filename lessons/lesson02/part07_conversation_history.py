import ollama

MODEL = "qwen2.5:7b"

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Keep your answers concise."
    }
]

while True:
    user_input = input("\nYou: ")

    if user_input.lower().strip() in ["exit", "quit"]:
        print("Goodbye!")
        break
    if not user_input.strip():
        continue

    # Add the user's message to history
    messages.append({
        "role": "user",
        "content": user_input
    })

    response = ollama.chat(
        model=MODEL,
        messages=messages,
        options={
            "temperature": 0,
            "num_predict": 150
        }
    )

    # Extract assistant response
    assistant_message = response.message

    print("\nAssistant:", assistant_message.content)

    # Save assistant response to history
    messages.append({
        "role": "assistant",
        "content": assistant_message.content
    })