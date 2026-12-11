
import os
import ollama
import psycopg2


# --------------------------------
# TOOL 1: PostgreSQL Tool
# --------------------------------

def get_total_orders():

    password = os.getenv("PGPASSWORD")

    if not password:
        raise ValueError("PostgreSQL password is not configured.")

    connection = psycopg2.connect(
        host="localhost",
        database="ecommerce_db",
        user="postgres",
        password="password",
        port=5432
    )

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM orders")

        result = cursor.fetchone()

        total_orders = result[0]

        cursor.close()

        return total_orders

    finally:
        connection.close()


# --------------------------------
# TOOL 2: Calculator Tool
# --------------------------------

def calculator_tool(a: int, b: int):

    return a + b


# --------------------------------
# REGISTER AVAILABLE TOOLS
# --------------------------------

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_total_orders",
            "description": "Get the total number of orders from the PostgreSQL ecommerce database.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculator_tool",
            "description": "Add two numbers together.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "integer",
                        "description": "First number"
                    },
                    "b": {
                        "type": "integer",
                        "description": "Second number"
                    }
                },
                "required": ["a", "b"]
            }
        }
    }
]


# --------------------------------
# AGENT INPUT
# --------------------------------

user_input = input("Ask your AI Agent: ")

messages = [
    {
        "role": "user",
        "content": user_input
    }
]


# --------------------------------
# AGENT EXECUTION LOOP
# --------------------------------

max_iterations = 5

for iteration in range(max_iterations):

    print(f"\nAgent Iteration: {iteration + 1}")

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=messages,
        tools=tools
    )

    # Store assistant response
    messages.append(response.message)

    # Check whether LLM requested a tool
    if not response.message.tool_calls:

        print("\nFinal AI Agent Response:")
        print(response.message.content)

        break

    # Execute requested tools
    for tool_call in response.message.tool_calls:

        tool_name = tool_call.function.name
        arguments = tool_call.function.arguments

        print("\nSelected Tool:", tool_name)
        print("Tool Arguments:", arguments)

        try:

            if tool_name == "get_total_orders":

                result = get_total_orders()

            elif tool_name == "calculator_tool":

                a = arguments["a"]
                b = arguments["b"]

                if (
                    isinstance(a, bool) or
                    isinstance(b, bool) or
                    not isinstance(a, int) or
                    not isinstance(b, int)
                ):
                    raise ValueError("Calculator arguments must be integers.")

                result = calculator_tool(a, b)

            else:

                raise ValueError("Unknown tool requested.")

            print("Python Tool Result:", result)

        except Exception as error:

            result = f"Tool execution failed: {error}"

            print(result)

        # Send tool result back to LLM
        messages.append({
            "role": "tool",
            "tool_name": tool_name,
            "content": str(result)
        })

else:

    print("\nAgent stopped: Maximum iterations reached.")
