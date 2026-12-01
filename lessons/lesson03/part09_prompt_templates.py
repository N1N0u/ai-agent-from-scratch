import ollama

MODEL = "qwen2.5:7b"

prompt_template = """
You are a {role}.

Your task is to explain {topic}.

Requirements:
- Target audience: {audience}
- Language: {language}
- Include one practical example.
- Keep your explanation under 100 words.
"""

# Dynamic values
prompt = prompt_template.format(
    role="Python instructor",
    topic="Python dictionaries",
    audience="complete beginners",
    language="simple English"
)

response = ollama.generate(
    model=MODEL,
    prompt=prompt,
    options={
        "temperature": 0,
        "num_predict": 150
    }
)

print(response.response)