
import pandas as pd

from src.fx_engine import to_decimal


def reconcile_intercompany(data: dict) -> pd.DataFrame:
    """Reconcile intercompany invoice references between entities.

    This function identifies missing counterpart records.
    It does not authorize accruals or elimination journals.
    """

    ic = data["intercompany"].copy()

    required_columns = [
        "reporting_entity",
        "counterparty",
        "doc_ref",
        "doc_currency",
        "doc_amount",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in ic.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing intercompany columns: {missing_columns}"
        )

    duplicate_mask = ic.duplicated(
        subset=["reporting_entity", "doc_ref"],
        keep=False,
    )

    if duplicate_mask.any():
        duplicates = ic.loc[
            duplicate_mask,
            ["reporting_entity", "doc_ref"]
        ].to_dict("records")

        raise ValueError(
            f"Duplicate invoice references within an entity: {duplicates}"
        )

    us_records = ic[
        (ic["reporting_entity"] == "US")
        & (ic["counterparty"] == "UK")
    ]

    uk_records = ic[
        (ic["reporting_entity"] == "UK")
        & (ic["counterparty"] == "US")
    ]

    us_refs = set(us_records["doc_ref"])
    uk_refs = set(uk_records["doc_ref"])

    all_refs = sorted(us_refs | uk_refs)

    results = []

    for reference in all_refs:

        us_row = us_records[
            us_records["doc_ref"] == reference
        ]

        uk_row = uk_records[
            uk_records["doc_ref"] == reference
        ]

        us_amount = None
        uk_amount = None
        status = "MATCHED"

        if not us_row.empty:
            us_amount = to_decimal(
                us_row.iloc[0]["doc_amount"]
            )

        if not uk_row.empty:
            uk_amount = to_decimal(
                uk_row.iloc[0]["doc_amount"]
            )

        if us_row.empty:
            status = "MISSING_US_RECORD"

        elif uk_row.empty:
            status = "MISSING_UK_RECORD"

        elif (
            str(us_row.iloc[0]["doc_currency"])
            != str(uk_row.iloc[0]["doc_currency"])
            or us_amount != uk_amount
        ):
            status = "AMOUNT_OR_CURRENCY_MISMATCH"

        results.append({
            "doc_ref": reference,
            "us_doc_amount": us_amount,
            "uk_doc_amount": uk_amount,
            "status": status,
        })

    return pd.DataFrame(results)


def summarize_intercompany_reconciliation(
    data: dict,
    reconciliation: pd.DataFrame,
) -> dict:
    """Summarize US-to-UK intercompany differences in document currency."""

    ic = data["intercompany"]

    us_records = ic[
        (ic["reporting_entity"] == "US")
        & (ic["counterparty"] == "UK")
    ]

    uk_records = ic[
        (ic["reporting_entity"] == "UK")
        & (ic["counterparty"] == "US")
    ]

    currencies = set(us_records["doc_currency"]) | set(
        uk_records["doc_currency"]
    )

    currency_summary = {}

    for currency in sorted(currencies):

        us_total = sum(
            (
                to_decimal(value)
                for value in us_records.loc[
                    us_records["doc_currency"] == currency,
                    "doc_amount",
                ]
            ),
            start=to_decimal("0"),
        )

        uk_total = sum(
            (
                to_decimal(value)
                for value in uk_records.loc[
                    uk_records["doc_currency"] == currency,
                    "doc_amount",
                ]
            ),
            start=to_decimal("0"),
        )

        currency_summary[currency] = {
            "us_total": us_total,
            "uk_total": uk_total,
            "difference": us_total - uk_total,
        }

    missing_uk = reconciliation[
        reconciliation["status"] == "MISSING_UK_RECORD"
    ]

    return {
        "currency_summary": currency_summary,
        "missing_uk_references": missing_uk["doc_ref"].tolist(),
        "exception_status": (
            "PENDING_SUPPORTING_EVIDENCE"
            if not missing_uk.empty
            else "NO_MISSING_UK_RECORDS"
        ),
    }
