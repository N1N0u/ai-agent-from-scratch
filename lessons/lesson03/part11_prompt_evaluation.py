import ollama

MODEL = "qwen2.5:7b"

prompts = {
    "Prompt A": """
    Explain SQL databases.
    """,

    "Prompt B": """
    You are an experienced database instructor.

    Explain SQL databases to a beginner.

    Requirements:
    - Use simple English.
    - Explain their main purpose.
    - Give one practical example.
    - Keep the answer under 100 words.
    """
}

for name, prompt in prompts.items():

    print(f"\n{'=' * 50}")
    print(name)
    print("=" * 50)

    response = ollama.generate(
        model=MODEL,
        prompt=prompt,
        options={
            "temperature": 0,
            "num_predict": 150
        }
    )

    print(response.response)