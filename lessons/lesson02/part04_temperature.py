import ollama

MODEL = "qwen2.5:7b"

prompt = "Give me one creative idea for a small business."

temperatures = [0, 0.3, 0.7, 1.0]

for attempt in range(3):
    response = ollama.generate(
        model=MODEL,
        prompt=prompt,
        stream=False,
        options={
            "temperature": 0,
            "num_predict": 100
        }
    )

    print(f"\nAttempt {attempt + 1}:")
    print(response.response)
    print("Generated tokens:", response.eval_count)