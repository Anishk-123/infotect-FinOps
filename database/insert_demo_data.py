from connection import get_connection

connection = get_connection()

try:
    connection.execute("DELETE FROM cloud_billing")

    connection.execute("""
        INSERT INTO cloud_billing VALUES
        ('AWS', 'EC2', 500),
        ('AWS', 'S3', 200),
        ('AWS', 'RDS', 300),
        ('Azure', 'VM', 700),
        ('Azure', 'Storage', 300)
    """)

    print("Sample billing data inserted successfully!")

finally:
    connection.close()
