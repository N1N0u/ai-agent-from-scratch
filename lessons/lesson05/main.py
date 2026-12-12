from config.settings import APP_NAME
from lessons.lesson05.model_adapter import OllamaAdapter
from lessons.lesson04.components.agent_core import AgentCore
from lessons.lesson04.components.conversation_state import ConversationState


def main():

    adapter = OllamaAdapter()
    state = ConversationState(
    system_prompt="You are a helpful AI assistant. Answer clearly and accurately."
)

    agent = AgentCore(
        model_adapter=adapter,
        conversation_state=state
    )

    print(APP_NAME)
    print("Type 'exit' to quit.")
    print("Type 'clear' to reset conversation.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() == "exit":
            break

        if user_input.lower() == "clear":
            state.clear()
            print("Conversation cleared.")
            continue

        if not user_input:
            continue

        response = agent.run(user_input)

        print("\nAssistant:", response)


if __name__ == "__main__":
    main()