class ConversationState:

    def __init__(self):
        self.messages = []

    def add_message(self, role: str, content: str):
        self.messages.append({
            "role": role,
            "content": content
        })

    def get_messages(self) -> list:
        return self.messages.copy()

    def clear(self):
        self.messages.clear()