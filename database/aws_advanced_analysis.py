from connection import get_connection

connection = get_connection()

try:
    print("\n1. SERVICE CATEGORY-WISE COST")

    print(connection.execute("""
        SELECT
            ServiceCategory,
            ROUND(SUM(BilledCost), 2) AS total_cost
        FROM aws_billing_raw
        GROUP BY ServiceCategory
        ORDER BY total_cost DESC
    """).fetchdf().to_string(index=False))

    print("\n2. REGION-WISE COST")

    print(connection.execute("""
        SELECT
            RegionName,
            ROUND(SUM(BilledCost), 2) AS total_cost,
            COUNT(*) AS records
        FROM aws_billing_raw
        GROUP BY RegionName
        ORDER BY total_cost DESC
    """).fetchdf().to_string(index=False))

    print("\n3. BILLED VS EFFECTIVE COST")

    print(connection.execute("""
        SELECT
            ROUND(SUM(BilledCost), 2) AS billed_cost,
            ROUND(SUM(EffectiveCost), 2) AS effective_cost,
            ROUND(
                SUM(BilledCost) - SUM(EffectiveCost), 2
            ) AS difference
        FROM aws_billing_raw
    """).fetchdf().to_string(index=False))

finally:
    connection.close()
