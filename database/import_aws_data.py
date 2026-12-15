from pathlib import Path
from connection import get_connection

# Locate the AWS Parquet file
file_path = Path(__file__).resolve().parents[2] / "aws_billing_clean.parquet"

if not file_path.exists():
    raise FileNotFoundError(f"AWS file not found: {file_path}")

connection = get_connection()

try:
    print("Importing AWS billing data...")

    connection.execute("""
        CREATE OR REPLACE TABLE aws_billing_raw AS
        SELECT *
        FROM read_parquet(?)
    """, [str(file_path)])

    count = connection.execute("""
        SELECT COUNT(*) FROM aws_billing_raw
    """).fetchone()[0]

    print("AWS data imported successfully!")
    print("Total records:", count)

    print("\nTable columns:")
    print(connection.execute("""
        DESCRIBE aws_billing_raw
    """).fetchdf().to_string(index=False))

finally:
    connection.close()
