import ollama

MODEL = "qwen2.5:7b"

response = ollama.generate(
    model=MODEL,
    prompt="Explain what an AI agent is in one sentence.",
    stream=False
)

print("Response:")
print(response.response)

print("\nGeneration metadata:")
print("Prompt tokens:", response.prompt_eval_count)
print("Generated tokens:", response.eval_count)
print(
    "Total duration:",
    response.total_duration / 1_000_000_000,
    "seconds"
)