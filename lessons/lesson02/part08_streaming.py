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

    if user_input.lower().strip() in ["exit", "quit","bye"]:
        print("Goodbye!")
        break
    
    if not user_input.strip():
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    print("\nAssistant: ", end="", flush=True)

    assistant_response = ""

    stream = ollama.chat(
        model=MODEL,
        messages=messages,
        stream=True,
        options={
            "temperature": 0,
            "num_predict": 150
        }
    )

    for chunk in stream:
        content = chunk.message.content

        print(content, end="", flush=True)
        assistant_response += content

    print()

    messages.append({
        "role": "assistant",
        "content": assistant_response
    })