from pathlib import Path
import duckdb

DB_PATH = Path(__file__).resolve().parent / "finops.duckdb"

def get_connection():
    return duckdb.connect(str(DB_PATH))

if __name__ == "__main__":
    connection = get_connection()
    try:
        print("DuckDB connected successfully!")
        print("Version:", connection.execute("SELECT version()").fetchone()[0])
    finally:
        connection.close()
