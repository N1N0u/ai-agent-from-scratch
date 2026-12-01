import json
import ollama

MODEL = "qwen2.5:7b"

schema = {
    "type": "object",
    "properties": {
        "task_type": {
            "type": "string",
            "enum": ["Programming", "Business", "Personal", "Other"]
        },
        "priority": {
            "type": "string",
            "enum": ["Low", "Medium", "High"]
        },
        "summary": {
            "type": "string"
        },
        "suggested_action": {
            "type": "string"
        }
    },
    "required": [
        "task_type",
        "priority",
        "summary",
        "suggested_action"
    ]
}

task = input("Enter a task: ")

response = ollama.chat(
    model=MODEL,
    messages=[
        {
            "role": "system",
            "content": """
            You are an AI task analyzer.

            Analyze the user's task.
            Classify it accurately.
            Keep the summary concise.
            If the task is unclear, mention that in the summary.
            Return only the required structured information.
            """
        },
        {
            "role": "user",
            "content": f"Analyze this task: {task}"
        }
    ],
    format=schema,
    options={
        "temperature": 0,
        "num_predict": 200
    }
)

result = json.loads(response.message.content)

print("\nTask Analysis:")
print(json.dumps(result, indent=4))