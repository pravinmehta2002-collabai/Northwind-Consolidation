
from decimal import Decimal
from src.data_quality import reconcile_subledger_controls

from src.data_loader import load_all_sources
from src.data_quality import (
    validate_uk_transaction_amounts,
    run_data_quality_checks,
)


def test_uk_foreign_currency_amounts_are_valid():
    data = load_all_sources()

    issues = validate_uk_transaction_amounts(data)

    assert issues == []


def test_blank_gbp_transaction_amount_is_allowed():
    data = load_all_sources()

    issues = validate_uk_transaction_amounts(data)

    assert not any(
        issue.category == "MISSING_FOREIGN_CURRENCY_AMOUNT"
        for issue in issues
    )


def test_data_quality_check_returns_issue_list():
    data = load_all_sources()

    issues = run_data_quality_checks(data)

    assert isinstance(issues, list)


def test_subledger_reconciliation_identifies_uk_mismatches():
    data = load_all_sources()

    issues = reconcile_subledger_controls(data)

    assert len(issues) == 2

    assert all(
        issue.category == "SUBLEDGER_CONTROL_MISMATCH"
        for issue in issues
    )

    assert all(
        issue.status == "REVIEW_REQUIRED"
        for issue in issues
    )

    assert {
        issue.record_reference for issue in issues
    } == {
        "UK:1100",
        "UK:2100",
    }


def test_subledger_reconciliation_does_not_modify_source_data():
    data = load_all_sources()

    original_uk_tb = data["tb_uk"].copy(deep=True)

    reconcile_subledger_controls(data)

    assert data["tb_uk"].equals(original_uk_tb)

def test_intercompany_missing_counterparty_is_reported():
    data = load_all_sources()

    issues = run_data_quality_checks(data)

    intercompany_issues = [
        issue for issue in issues
        if issue.category == "MISSING_COUNTERPARTY_RECORD"
    ]

    assert len(intercompany_issues) == 1

    issue = intercompany_issues[0]

    assert issue.record_reference == "INV-US-2291"
    assert issue.severity == "HIGH"
    assert issue.status == "REVIEW_REQUIRED"
    assert "10160.00 USD" in issue.evidence