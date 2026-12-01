import ollama

MODEL = "qwen2.5:7b"

CONFIG = {
    "temperature": 0,
    "num_predict": 200,
    "num_ctx": 2048
}

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Give clear and concise answers."
    }
]

while True:
    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit","bye"]:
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
        options=CONFIG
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

    print("\n--- Request Metrics ---")
    print("Conversation messages:", len(messages))
    print("Prompt tokens:", chunk.prompt_eval_count)
    print("Generated tokens:", chunk.eval_count)

    if chunk.eval_duration:
        speed = chunk.eval_count / (chunk.eval_duration / 1_000_000_000)
        print(f"Generation speed: {speed:.2f} tokens/second")