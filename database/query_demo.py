from connection import get_connection

connection = get_connection()

try:
    print("\n1. ALL BILLING RECORDS")
    print(connection.execute("""
        SELECT * FROM cloud_billing
    """).fetchdf())

    print("\n2. TOTAL CLOUD COST")
    print(connection.execute("""
        SELECT SUM(cost) AS total_cost
        FROM cloud_billing
    """).fetchdf())

    print("\n3. COST BY PROVIDER")
    print(connection.execute("""
        SELECT provider, SUM(cost) AS total_cost
        FROM cloud_billing
        GROUP BY provider
    """).fetchdf())

finally:
    connection.close()
