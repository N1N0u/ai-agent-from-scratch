import ollama

from .model_interface import ModelInterface


class OllamaAdapter(ModelInterface):

    def __init__(self, model: str):
        self.model = model

    def generate(self, messages: list) -> str:

        response = ollama.chat(
            model=self.model,
            messages=messages,
            options={
                "temperature": 0,
                "num_predict": 150
            }
        )

        return response.message.content