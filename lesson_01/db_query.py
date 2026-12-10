
import psycopg2

try:
    # Step 1: Connect to PostgreSQL
    connection = psycopg2.connect(
        host="localhost",
        database="ecommerce_db",
        user="postgres",
        password="YOUR_POSTGRES_PASSWORD",
        port="5432"
    )

    print("Database connected successfully!")

    # Step 2: Create cursor
    cursor = connection.cursor()

    # Step 3: Execute SQL query
    query = "SELECT COUNT(*) FROM orders"

    cursor.execute(query)

    # Step 4: Retrieve query result
    result = cursor.fetchone()

    # Step 5: Display result
    print("Total Orders:", result[0])

    # Step 6: Close resources
    cursor.close()
    connection.close()

except Exception as error:
    print("Error:", error)
