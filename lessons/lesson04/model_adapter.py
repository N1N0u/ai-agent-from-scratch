import ollama


class OllamaAdapter:

    def __init__(self, model: str):
        self.model = model

    def generate(self, prompt: str) -> str:

        response = ollama.generate(
            model=self.model,
            prompt=prompt,
            options={
                "temperature": 0,
                "num_predict": 150
            }
        )

        return response.response