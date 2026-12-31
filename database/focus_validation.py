import duckdb

DB_PATH = "database/finops.duckdb"


def validate_normalization():
    con = duckdb.connect(DB_PATH, read_only=True)

    source_count = con.execute(
        "SELECT COUNT(*) FROM aws_billing_raw"
    ).fetchone()[0]

    normalized_count = con.execute(
        "SELECT COUNT(*) FROM focus_normalized"
    ).fetchone()[0]

    source_costs = con.execute("""
        SELECT
            ROUND(SUM(BilledCost), 2),
            ROUND(SUM(EffectiveCost), 2)
        FROM aws_billing_raw
    """).fetchone()

    normalized_costs = con.execute("""
        SELECT
            ROUND(SUM(BilledCost), 2),
            ROUND(SUM(EffectiveCost), 2)
        FROM focus_normalized
    """).fetchone()

    null_counts = con.execute("""
        SELECT
            COUNT(*) FILTER (WHERE ProviderName IS NULL),
            COUNT(*) FILTER (WHERE ServiceName IS NULL),
            COUNT(*) FILTER (WHERE EffectiveCost IS NULL)
        FROM focus_normalized
    """).fetchone()

    checks = {
        "Record count": source_count == normalized_count,
        "Billed cost": source_costs[0] == normalized_costs[0],
        "Effective cost": source_costs[1] == normalized_costs[1],
        "Provider null check": null_counts[0] == 0,
        "Service null check": null_counts[1] == 0,
        "Effective cost null check": null_counts[2] == 0,
    }

    print("\n===== FOCUS NORMALIZATION VALIDATION =====")

    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")

    print(f"\nSource records: {source_count}")
    print(f"Normalized records: {normalized_count}")
    print(f"Billed cost: ${normalized_costs[0]}")
    print(f"Effective cost: ${normalized_costs[1]}")

    con.close()

    if all(checks.values()):
        print("\nALL VALIDATION CHECKS PASSED!")
    else:
        raise SystemExit("\nVALIDATION FAILED!")


if __name__ == "__main__":
    validate_normalization()
