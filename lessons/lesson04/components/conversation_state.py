class ConversationState:

    def __init__(self):
        self.messages = []

    def add_message(self, role: str, content: str):
        self.messages.append({
            "role": role,
            "content": content
        })

    def add_system_message(self, content: str):
        self.add_message("system", content)

    def add_user_message(self, content: str):
        self.add_message("user", content)

    def add_assistant_message(self, content: str):
        self.add_message("assistant", content)

    def get_messages(self) -> list:
        return self.messages.copy()

    def clear(self):
        self.messages.clear()