import ollama

from config.settings import MODEL, TEMPERATURE, MAX_TOKENS
from lessons.lesson04.components.model_interface import ModelInterface


class OllamaAdapter(ModelInterface):

    def __init__(self):
        self.model = MODEL

    def generate(self, messages: list) -> str:

        response = ollama.chat(
            model=self.model,
            messages=messages,
            options={
                "temperature": TEMPERATURE,
                "num_predict": MAX_TOKENS
            }
        )

        return response.message.content