from model_interface import ModelInterface
from conversation_state import ConversationState


class AgentCore:

    def __init__(
        self,
        model_adapter: ModelInterface,
        conversation_state: ConversationState
    ):
        self.model_adapter = model_adapter
        self.conversation_state = conversation_state

    def run(self, user_input: str) -> str:

        self.conversation_state.add_message(
            role="user",
            content=user_input
        )

        messages = self.conversation_state.get_messages()

        response = self.model_adapter.generate(messages)

        self.conversation_state.add_message(
            role="assistant",
            content=response
        )

        return response