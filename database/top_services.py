from connection import get_connection

connection = get_connection()

try:
    print("\nTOP 3 MOST EXPENSIVE SERVICES")

    result = connection.execute("""
        SELECT
            service,
            SUM(cost) AS total_cost
        FROM cloud_billing
        GROUP BY service
        ORDER BY total_cost DESC, service ASC
        LIMIT 3
    """).fetchdf()

    print(result)

finally:
    connection.close()
