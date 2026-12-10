
import psycopg2


# Tool 1: Calculator Tool
def calculator_tool():

    num1 = 100
    num2 = 200

    result = num1 + num2

    return result


# Tool 2: PostgreSQL Database Tool
def database_tool():

    connection = None
    cursor = None

    try:
        # Connect to PostgreSQL
        connection = psycopg2.connect(
            host="localhost",
            database="ecommerce_db",
            user="postgres",
            password="YOUR_POSTGRES_PASSWORD",
            port="5432"
        )

        # Create cursor
        cursor = connection.cursor()

        # Execute SQL query
        query = "SELECT COUNT(*) FROM orders"

        cursor.execute(query)

        # Fetch database result
        result = cursor.fetchone()

        return f"{result[0]} orders available"

    except Exception as error:

        return f"Database error: {error}"

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# Basic Agent
def basic_agent(user_input):

    user_input = user_input.lower()

    if "calculate" in user_input:

        result = calculator_tool()

        return f"Calculation result: {result}"

    elif "orders" in user_input or "records" in user_input:

        result = database_tool()

        return f"Database information: {result}"

    else:

        return "Sorry, I don't know how to perform this task."


# User Input
task = input("What do you want me to do? ")

# Agent Execution
response = basic_agent(task)

print("\nAgent Response:")
print(response)
