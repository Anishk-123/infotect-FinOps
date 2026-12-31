import duckdb

DB_PATH = "database/finops.duckdb"


def normalize_aws_data():
    con = duckdb.connect(DB_PATH)

    print("Starting FOCUS normalization...")

    con.execute("""
        CREATE OR REPLACE TABLE focus_normalized AS
        SELECT
            CAST(ProviderName AS VARCHAR) AS ProviderName,
            CAST(BillingAccountId AS VARCHAR) AS BillingAccountId,
            CAST(BillingAccountName AS VARCHAR) AS BillingAccountName,
            CAST(BillingCurrency AS VARCHAR) AS BillingCurrency,
            CAST(BillingPeriodStart AS TIMESTAMP) AS BillingPeriodStart,
            CAST(BillingPeriodEnd AS TIMESTAMP) AS BillingPeriodEnd,
            CAST(ChargeCategory AS VARCHAR) AS ChargeCategory,
            CAST(ChargeDescription AS VARCHAR) AS ChargeDescription,
            CAST(ChargePeriodStart AS TIMESTAMP) AS ChargePeriodStart,
            CAST(ChargePeriodEnd AS TIMESTAMP) AS ChargePeriodEnd,
            CAST(EffectiveCost AS DOUBLE) AS EffectiveCost,
            CAST(BilledCost AS DOUBLE) AS BilledCost,
            CAST(ServiceName AS VARCHAR) AS ServiceName,
            CAST(ServiceCategory AS VARCHAR) AS ServiceCategory,
            CAST(RegionId AS VARCHAR) AS RegionId,
            CAST(RegionName AS VARCHAR) AS RegionName,
            CAST(ResourceId AS VARCHAR) AS ResourceId,
            CAST(ResourceType AS VARCHAR) AS ResourceType,
            CAST(SubAccountId AS VARCHAR) AS SubAccountId,
            CAST(SubAccountName AS VARCHAR) AS SubAccountName,
            CAST(ConsumedQuantity AS DOUBLE) AS ConsumedQuantity,
            CAST(ConsumedUnit AS VARCHAR) AS ConsumedUnit
        FROM aws_billing_raw
    """)

    print("\nTotal normalized records:")
    print(con.execute(
        "SELECT COUNT(*) FROM focus_normalized"
    ).fetchone()[0])

    print("\nNormalized sample:")
    print(con.execute(
        "SELECT * FROM focus_normalized LIMIT 5"
    ).fetchdf().to_string(index=False))

    print("\nNull validation:")
    print(con.execute("""
        SELECT
            COUNT(*) FILTER (WHERE ProviderName IS NULL) AS missing_provider,
            COUNT(*) FILTER (WHERE ServiceName IS NULL) AS missing_service,
            COUNT(*) FILTER (WHERE EffectiveCost IS NULL) AS missing_effective_cost
        FROM focus_normalized
    """).fetchdf().to_string(index=False))

    con.close()
    print("\nFOCUS normalization completed!")


if __name__ == "__main__":
    normalize_aws_data()
