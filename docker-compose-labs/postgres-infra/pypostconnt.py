import psycopg2

try:
    connection = psycopg2.connect(
        database="postgres",
        user="postgres",
        password="postgres",
        host="localhost",
        port="5432"
    )
    cursor = connection.cursor()
    print("Successfully connected to PostgreSQL")
except psycopg2.Error as e:
    print(f"Error connecting to PostgreSQL: {e}")
finally:
  if connection:
    cursor.close()
    connection.close()
    print("PostgreSQL connection is closed")
