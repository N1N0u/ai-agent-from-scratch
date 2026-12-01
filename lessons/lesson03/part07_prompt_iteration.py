import ollama

MODEL = "qwen2.5:7b"

prompts = [
    "Explain APIs.",

    """
    You are a technical instructor.

    Explain what an API is to a beginner.
    Use a real-world analogy.
    Give one practical Python example.
    Use simple English.
    Keep the explanation under 120 words.
    """
]

for index, prompt in enumerate(prompts, start=1):

    print(f"\n{'=' * 50}")
    print(f"PROMPT {index}")
    print("=" * 50)

    response = ollama.generate(
        model=MODEL,
        prompt=prompt,
        options={
            "temperature": 0,
            "num_predict": 180
        }
    )

    print(response.response)