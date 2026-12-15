from connection import get_connection

connection = get_connection()

try:
    print("\n1. TOTAL AWS BILLED COST")

    print(connection.execute("""
        SELECT
            BillingCurrency,
            ROUND(SUM(BilledCost), 2) AS total_cost
        FROM aws_billing_raw
        GROUP BY BillingCurrency
    """).fetchdf().to_string(index=False))

    print("\n2. TOP 10 AWS SERVICES")

    print(connection.execute("""
        SELECT
            ServiceName,
            ROUND(SUM(BilledCost), 2) AS total_cost
        FROM aws_billing_raw
        GROUP BY ServiceName
        ORDER BY total_cost DESC
        LIMIT 10
    """).fetchdf().to_string(index=False))

finally:
    connection.close()
