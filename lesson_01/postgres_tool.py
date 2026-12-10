

import psycopg2

def get_total_orders():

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

        cursor = connection.cursor()

        # Execute SQL query
        query = "SELECT COUNT(*) FROM orders"
        cursor.execute(query)

        # Fetch database result
        result = cursor.fetchone()

        return result[0]

    except Exception as error:
        return f"Database error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


# Test PostgreSQL tool
total = get_total_orders()

print("Total Orders:", total)
