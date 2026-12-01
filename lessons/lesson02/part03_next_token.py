import ollama

MODEL = "qwen2.5:7b"

#prompt = "The capital of France is"
prompt = "Artificial intelligence will change"
response = ollama.generate(
    model=MODEL,
    prompt=prompt,
    stream=False,
    options={
        "temperature": 0,
        "num_predict": 20
    }
)

print("Prompt:")
print(prompt)

print("\nGenerated response:")
print(response.response)

print("\nGenerated tokens:", response.eval_count)