from model_adapter import OllamaAdapter
from agent_core import AgentCore


MODEL = "qwen2.5:7b"


def main():

    adapter = OllamaAdapter(model=MODEL)

    agent = AgentCore(model_adapter=adapter)

    print("AI Agent")
    print("Type 'exit' to quit.")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        if not user_input.strip():
            continue

        response = agent.run(user_input)

        print("\nAssistant:", response)


if __name__ == "__main__":
    main()