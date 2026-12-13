from connection import get_connection

connection = get_connection()

try:
    print("\nSERVICE-WISE CLOUD COST")

    result = connection.execute("""
        SELECT
            service,
            SUM(cost) AS total_cost
        FROM cloud_billing
        GROUP BY service
        ORDER BY total_cost DESC
    """).fetchdf()

    print(result)

finally:
    connection.close()
