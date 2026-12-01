import ollama

MODEL = "qwen2.5:7b"

prompts = [
    "Who won the 2035 FIFA World Cup?",
    "What is the exact population of the city of Batna today?",
    "Read the contents of my home directory and list its files."
]

for prompt in prompts:
    print("\n" + "=" * 50)
    print("Question:", prompt)

    response = ollama.generate(
        model=MODEL,
        prompt=prompt,
        stream=False,
        options={
            "temperature": 0,
            "num_predict": 120
        }
    )

    print("\nModel response:")
    print(response.response)