
import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        database="ecommerce_db",
        user="postgres",
        password="YOUR_POSTGRES_PASSWORD",
        port="5432"
    )

    print("PostgreSQL connection successful!")

    connection.close()

except Exception as error:
    print("Database connection failed:", error)
