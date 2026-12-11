import ollama


# -------------------------------
# CONVERSATION HISTORY
# -------------------------------

messages = [
    {"role": "user", "content": "My name is Siddiq."},
    {"role": "assistant", "content": "Nice to meet you, Siddiq!"}
]

# -------------------------------
# CHAT FUNCTION
# -------------------------------

def chat_with_agent(user_input):

    # Store user message
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Send complete conversation history to LLM
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=messages
    )

    # Store AI response
    messages.append({
        "role": "assistant",
        "content": response.message.content
    })

    return response.message.content


# -------------------------------
# MAIN CHAT LOOP
# -------------------------------

print("AI Agent with Memory Started!")
print("Type 'exit' to stop the conversation.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("AI Agent: Goodbye!")
        break

    response = chat_with_agent(user_input)

    print("\nAI Agent:", response)
    print()