import duckdb

connection = duckdb.connect()

try:
    file_path = "../aws_billing_clean.parquet"

    print("\n1. DUPLICATE ID CHECK")
    print(connection.execute(f"""
        SELECT
            COUNT(*) AS total_rows,
            COUNT(DISTINCT Id) AS unique_ids,
            COUNT(*) - COUNT(DISTINCT Id) AS duplicate_id_count
        FROM read_parquet('{file_path}')
    """).fetchdf().to_string(index=False))

    print("\n2. BILLING PERIOD")
    print(connection.execute(f"""
        SELECT
            MIN(BillingPeriodStart) AS first_period,
            MAX(BillingPeriodEnd) AS last_period
        FROM read_parquet('{file_path}')
    """).fetchdf().to_string(index=False))

    print("\n3. COST VALIDATION")
    print(connection.execute(f"""
        SELECT
            ROUND(SUM(BilledCost), 2) AS total_billed_cost,
            ROUND(SUM(EffectiveCost), 2) AS total_effective_cost,
            COUNT(*) FILTER (WHERE BilledCost < 0) AS negative_cost_rows,
            COUNT(*) FILTER (WHERE EffectiveCost IS NULL) AS null_effective_cost
        FROM read_parquet('{file_path}')
    """).fetchdf().to_string(index=False))

    print("\n4. UNIQUE SERVICES")
    print(connection.execute(f"""
        SELECT COUNT(DISTINCT ServiceName) AS unique_services
        FROM read_parquet('{file_path}')
    """).fetchdf().to_string(index=False))

finally:
    connection.close()
