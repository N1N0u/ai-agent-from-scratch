import ollama

MODEL = "qwen2.5:7b"

prompt = "Explain how an AI agent works in five sentences."

response = ollama.generate(
    model=MODEL,
    prompt=prompt,
    stream=True,
    options={
        "temperature": 0,
        "num_predict": 100
    }
)

print("Response:")

full_response = ""
final_chunk = None

for chunk in response:
    print(chunk.response, end="", flush=True)
    full_response += chunk.response
    final_chunk = chunk

print("\n\nPerformance Metrics:")

print("Prompt tokens:", final_chunk.prompt_eval_count)
print("Generated tokens:", final_chunk.eval_count)

print(
    "Prompt processing time:",
    final_chunk.prompt_eval_duration / 1_000_000_000,
    "seconds"
)

print(
    "Generation time:",
    final_chunk.eval_duration / 1_000_000_000,
    "seconds"
)

print(
    "Total duration:",
    final_chunk.total_duration / 1_000_000_000,
    "seconds"
)

print(
    "Tokens per second:",
    final_chunk.eval_count / (final_chunk.eval_duration / 1_000_000_000)
)