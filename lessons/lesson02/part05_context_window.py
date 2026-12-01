import ollama

MODEL = "qwen2.5:7b"

# prompt = """
# Explain how an AI agent works.
# Include its main components:
# 1. User input
# 2. Agent core
# 3. Language model
# 4. Tools
# 5. Memory
# 6. Final response
# """
prompt = """
Explain AI agents in detail.

Discuss:
1. Artificial intelligence
2. Large language models
3. Tokenization
4. Next-token prediction
5. Temperature
6. Context windows
7. Conversation history
8. Memory
9. Tool calling
10. Planning
11. Execution
12. Error handling
13. Security
14. Monitoring
15. Real-world applications

Explain every point with examples.
"""
response = ollama.generate(
    model=MODEL,
    prompt=prompt,
    stream=False,
    options={
        "num_ctx": 2048,
        "num_predict": 150,
        "temperature": 0
    }
)

print("Response:")
print(response.response)

print("\nContext information:")
print("Prompt tokens:", response.prompt_eval_count)
print("Generated tokens:", response.eval_count)
print("Configured context window:", 2048)