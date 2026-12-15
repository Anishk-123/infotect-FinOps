import duckdb

connection = duckdb.connect()

try:
    print("\nAWS TABLE STRUCTURE")

    result = connection.execute("""
        DESCRIBE
        SELECT *
        FROM read_parquet('../aws_billing_clean.parquet')
    """).fetchdf()

    print(result.to_string(index=False))

    print("\nTOTAL ROWS")

    count = connection.execute("""
        SELECT COUNT(*)
        FROM read_parquet('../aws_billing_clean.parquet')
    """).fetchone()[0]

    print(count)

finally:
    connection.close()
