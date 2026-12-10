
import ollama

# 1. Python tool
def calculator_tool(a: int, b: int):
    return a + b


# 2. Tool definition
tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator_tool",
            "description": "Add two numbers together",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"}
                },
                "required": ["a", "b"]
            }
        }
    }
]


# 3. Initial conversation
messages = [
    {
        "role": "user",
        "content": "Calculate the sum of 150 and 250"
    }
]


# 4. Ask Qwen to decide whether to call a tool
response = ollama.chat(
    model="qwen2.5:3b",
    messages=messages,
    tools=tools
)

# Preserve Qwen's assistant tool-call message
messages.append(response.message)


# 5. Execute requested tools
if response.message.tool_calls:

    for tool_call in response.message.tool_calls:

        if tool_call.function.name == "calculator_tool":

            arguments = tool_call.function.arguments

            result = calculator_tool(
                arguments["a"],
                arguments["b"]
            )

            print("Python Tool Result:", result)

            # 6. Send tool result back to Qwen
            messages.append({
                "role": "tool",
                "tool_name": "calculator_tool",
                "content": str(result)
            })


    # 7. Ask Qwen to generate the final answer
    final_response = ollama.chat(
        model="qwen2.5:3b",
        messages=messages,
        tools=tools
    )

    print("\nFinal AI Agent Response:")
    print(final_response.message.content)

else:
    print("Qwen Response:", response.message.content)
