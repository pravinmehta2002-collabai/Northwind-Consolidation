
from src.data_loader import load_all_sources
from src.intercompany_reconciliation import (
    reconcile_intercompany,
    summarize_intercompany_reconciliation,
)


def test_intercompany_invoice_matching():
    data = load_all_sources()

    result = reconcile_intercompany(data)

    assert len(result) == 5
    assert (result["status"] == "MATCHED").sum() == 4
    assert (
        result["status"] == "MISSING_UK_RECORD"
    ).sum() == 1

    missing = result[
        result["status"] == "MISSING_UK_RECORD"
    ]

    assert missing.iloc[0]["doc_ref"] == "INV-US-2291"


def test_intercompany_currency_difference():
    data = load_all_sources()

    result = reconcile_intercompany(data)

    summary = summarize_intercompany_reconciliation(
        data,
        result,
    )

    usd = summary["currency_summary"]["USD"]

    assert usd["us_total"] == 640000
    assert usd["uk_total"] == 629840
    assert usd["difference"] == 10160

    assert summary["missing_uk_references"] == [
        "INV-US-2291"
    ]

    assert summary["exception_status"] == (
        "PENDING_SUPPORTING_EVIDENCE"
    )
