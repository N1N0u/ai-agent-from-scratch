import ollama

MODEL = "qwen2.5:7b"

prompts = [
    "Explain Python.",

    """
    You are a Python programming instructor.
    Explain what Python is to someone who is learning programming.
    Use simple language and give two practical examples.
    Keep your answer under 100 words.
    """
]

for index, prompt in enumerate(prompts, start=1):

    print(f"\n{'=' * 50}")
    print(f"PROMPT {index}")
    print("=" * 50)

    response = ollama.generate(
        model=MODEL,
        prompt=prompt,
        stream=False,
        options={
            "temperature": 0,
            "num_predict": 150
        }
    )

    print(response.response)