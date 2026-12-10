
import ollama
import psycopg2


# 1. PostgreSQL Tool
def get_total_orders():

    connection = None
    cursor = None

    try:
        connection = psycopg2.connect(
            host="localhost",
            database="ecommerce_db",
            user="postgres",
            password="YOUR_POSTGRES_PASSWORD",
            port="5432"
        )

        cursor = connection.cursor()

        query = "SELECT COUNT(*) FROM orders"
        cursor.execute(query)

        result = cursor.fetchone()

        return result[0]

    except Exception as error:
        return f"Database error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# 2. Describe PostgreSQL Tool to Qwen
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
    }
]


# 3. Get User Input
user_input = input("Ask your Data Agent: ")

messages = [
    {
        "role": "user",
        "content": user_input
    }
]


# 4. Send Request to Qwen
response = ollama.chat(
    model="qwen2.5:3b",
    messages=messages,
    tools=tools
)

messages.append(response.message)


# 5. Execute Requested Tool
if response.message.tool_calls:

    for tool_call in response.message.tool_calls:

        if tool_call.function.name == "get_total_orders":

            print("\nExecuting PostgreSQL Tool...")

            result = get_total_orders()

            print("Database Result:", result)

            # 6. Send Tool Result Back to Qwen
            messages.append({
                "role": "tool",
                "tool_name": "get_total_orders",
                "content": str(result)
            })


    # 7. Generate Final Answer
    final_response = ollama.chat(
        model="qwen2.5:3b",
        messages=messages,
        tools=tools
    )

    print("\nAI Agent Response:")
    print(final_response.message.content)

else:
    print("\nAI Agent Response:")
    print(response.message.content)
