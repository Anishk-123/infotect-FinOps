import duckdb

connection = duckdb.connect()

try:
    file_path = "../aws_billing_clean.parquet"

    print("\n1. PROVIDER")
    print(connection.execute(f"""
        SELECT ProviderName, COUNT(*) AS records
        FROM read_parquet('{file_path}')
        GROUP BY ProviderName
    """).fetchdf())

    print("\n2. BILLING CURRENCY")
    print(connection.execute(f"""
        SELECT BillingCurrency, COUNT(*) AS records
        FROM read_parquet('{file_path}')
        GROUP BY BillingCurrency
    """).fetchdf())

    print("\n3. TOP 10 SERVICES")
    print(connection.execute(f"""
        SELECT ServiceName, COUNT(*) AS records,
               ROUND(SUM(BilledCost), 2) AS total_billed_cost
        FROM read_parquet('{file_path}')
        GROUP BY ServiceName
        ORDER BY total_billed_cost DESC
        LIMIT 10
    """).fetchdf())

    print("\n4. NULL CHECK")
    print(connection.execute(f"""
        SELECT
            COUNT(*) AS total_records,
            COUNT(*) FILTER (WHERE BilledCost IS NULL) AS null_cost,
            COUNT(*) FILTER (WHERE ServiceName IS NULL) AS null_service,
            COUNT(*) FILTER (WHERE ProviderName IS NULL) AS null_provider
        FROM read_parquet('{file_path}')
    """).fetchdf())

finally:
    connection.close()
