import ollama

MODEL = "qwen2.5:7b"


# Responsibility 1: Communicate with the LLM
def ask_llm(prompt: str) -> str:

    response = ollama.generate(
        model=MODEL,
        prompt=prompt,
        options={
            "temperature": 0,
            "num_predict": 150
        }
    )

    return response.response


# Responsibility 2: Handle the user interaction
def run_chatbot():

    print("Simple AI Assistant")
    print("Type 'exit' to quit.")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        if not user_input.strip():
            continue

        answer = ask_llm(user_input)

        print("\nAssistant:", answer)


# Application entry point
if __name__ == "__main__":
    run_chatbot()