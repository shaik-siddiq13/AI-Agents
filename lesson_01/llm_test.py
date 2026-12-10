
import ollama

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "What is a data pipeline?"
        }
    ]
)

print("Complete Response:")
print(response)

print("\nOnly Generated Text:")
print(response["message"]["content"])

print("\nModel Name:")
print(response["model"])
