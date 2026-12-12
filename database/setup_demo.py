from connection import get_connection

connection = get_connection()

try:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS cloud_billing (
            provider VARCHAR,
            service VARCHAR,
            cost DOUBLE
        )
    """)

    print("Cloud billing table created successfully!")

finally:
    connection.close()
