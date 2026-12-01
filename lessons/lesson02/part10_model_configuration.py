import ollama

MODEL = "qwen2.5:7b"

CONFIG = {
    "temperature": 0,
    "num_predict": 200,
    "num_ctx": 2048,
    "top_p": 0.9,
    "top_k": 40
}

prompt = """
Explain how an AI agent uses an LLM.
Include:
1. What the LLM does.
2. Why context matters.
3. Why temperature matters.
"""

response = ollama.generate(
    model=MODEL,
    prompt=prompt,
    stream=False,
    options=CONFIG
)

print("Model:", MODEL)
print("\nConfiguration:")

for key, value in CONFIG.items():
    print(f"{key}: {value}")

print("\nResponse:")
print(response.response)

print("\nToken information:")
print("Prompt tokens:", response.prompt_eval_count)
print("Generated tokens:", response.eval_count)