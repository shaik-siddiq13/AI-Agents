
import os
import psycopg2


# --------------------------------
# DATABASE CONNECTION
# --------------------------------

def get_db_connection():

    password = os.getenv("PGPASSWORD")

    if not password:
        raise ValueError(
            "PostgreSQL password is not configured."
        )

    connection = psycopg2.connect(
        host="localhost",
        database="ecommerce_dbb",
        user="postgres",
        password=password,
        port=5432
    )

    return connection

# --------------------------------
# SAVE OR UPDATE MEMORY
# --------------------------------

def save_memory(key, value):

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            query = """
                INSERT INTO agent_memory
                    (memory_key, memory_value)
                VALUES (%s, %s)
            """

            cursor.execute(query, (key, value))

        connection.commit()

        print(f"Memory saved: {key} = {value}")   

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# --------------------------------
# RETRIEVE MEMORY
# --------------------------------

def get_memory(key):

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            query = """
                SELECT memory_value
                FROM agent_memory
                WHERE memory_key = %s
                ORDER BY updated_at DESC, memory_id DESC
                LIMIT 1
            """

            cursor.execute(query, (key,))

            result = cursor.fetchone()

            if result:
                return result[0]

            return None

    finally:
        connection.close()


# --------------------------------
# TEST MEMORY FUNCTIONS
# --------------------------------

if __name__ == "__main__":

    print("Testing PostgreSQL Long-Term Memory")

    save_memory("name", "Siddiq")

    save_memory("profession", "Data Engineer")

    print("\nRetrieving Memories...")

    name = get_memory("name")
    profession = get_memory("profession")

    print("Name:", name)
    print("Profession:", profession)
