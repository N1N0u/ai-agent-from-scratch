from model_adapter import OllamaAdapter


class AgentCore:

    def __init__(self, model_adapter: OllamaAdapter):
        self.model_adapter = model_adapter

    def run(self, user_input: str) -> str:

        response = self.model_adapter.generate(user_input)

        return response