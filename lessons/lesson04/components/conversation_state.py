from copy import deepcopy


class ConversationState:
    def __init__(self):
        self.messages = []

    def add_message(self, role: str, content: str):
        allowed_roles = {"system", "user", "assistant"}

        if role not in allowed_roles:
            raise ValueError(f"Invalid message role: {role}")

        if not isinstance(content, str):
            raise TypeError("Message content must be a string")

        content = content.strip()

        if not content:
            raise ValueError("Message content cannot be empty")

        self.messages.append({
            "role": role,
            "content": content
        })

    def get_messages(self) -> list:
        return deepcopy(self.messages)

    def remove_last_message(self):
        if self.messages:
            return self.messages.pop()

        return None

    def remove_message(self, index: int):
        if not 0 <= index < len(self.messages):
            raise IndexError("Message index out of range")

        if self.messages[index]["role"] == "system":
            raise ValueError("Cannot remove system instructions")

        return self.messages.pop(index)

    def clear(self):
        self.messages = [
            message
            for message in self.messages 
            if message["role"] == "system"
        ]