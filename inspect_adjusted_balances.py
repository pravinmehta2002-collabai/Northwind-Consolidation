
from src.data_loader import load_all_sources
from src.trial_balance import build_adjusted_trial_balance


data = load_all_sources()
tb = build_adjusted_trial_balance(data)


# Preserve all records, including blocked records.
mapped = tb.copy()

# Convert blank group account codes into an explicit review category.
mapped["reporting_account_code"] = (
    mapped["group_account_code"]
    .astype("string")
    .str.strip()
    .replace("", "UNMAPPED_BLOCKED")
    .fillna("UNMAPPED_BLOCKED")
)

mapped["reporting_account_name"] = (
    mapped["group_account_name"]
    .astype("string")
    .str.strip()
    .replace("", "Unclassified - Human Review Required")
    .fillna("Unclassified - Human Review Required")
)


# Aggregate all records by entity, currency and reporting account.
summary = (
    mapped.groupby(
        [
            "entity_id",
            "functional_currency",
            "reporting_account_code",
            "reporting_account_name",
        ],
        dropna=False,
    )
    .agg(
        debit=("debit", "sum"),
        credit=("credit", "sum"),
        records=("account_code", "size"),
    )
    .reset_index()
)

summary["net_debit"] = summary["debit"] - summary["credit"]


print("ACCOUNT-WISE ADJUSTED BALANCES:")
print(
    summary.sort_values(
        ["entity_id", "reporting_account_code"]
    ).to_string(index=False)
)


print("\nENTITY RECONCILIATION:")
entity_summary = (
    summary.groupby("entity_id")
    .agg(
        total_debit=("debit", "sum"),
        total_credit=("credit", "sum"),
        total_accounts=("reporting_account_code", "nunique"),
    )
)

entity_summary["difference"] = (
    entity_summary["total_debit"]
    - entity_summary["total_credit"]
)

print(entity_summary.to_string())


print("\nBLOCKED RECORDS:")
blocked = tb[tb["mapping_status"] == "BLOCKED"]

print(
    blocked[
        [
            "entity_id",
            "account_code",
            "account_name",
            "debit",
            "credit",
            "mapping_issue",
        ]
    ].to_string(index=False)
)
