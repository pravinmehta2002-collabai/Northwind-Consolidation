
from decimal import Decimal, InvalidOperation

from src.models import DataQualityIssue

from src.intercompany_reconciliation import (
    reconcile_intercompany,
    summarize_intercompany_reconciliation,
)


def validate_uk_transaction_amounts(data: dict) -> list[DataQualityIssue]:
    """Validate transaction amounts for foreign-currency UK records."""

    uk_tb = data["tb_uk"]
    issues = []

    for index, row in uk_tb.iterrows():
        currency = str(row["txn_currency"]).strip().upper()
        amount = str(row["txn_amount"]).strip()

        # GBP is the UK functional currency.
        # Its transaction amount may legitimately be blank.
        if currency == "GBP":
            continue

        issue_id = f"DQ-UK-TXN-{index + 1:03d}"

        if not amount:
            issues.append(
                DataQualityIssue(
                    issue_id=issue_id,
                    source_file="tb_uk.csv",
                    record_reference=str(row["nominal_code"]),
                    category="MISSING_FOREIGN_CURRENCY_AMOUNT",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Transaction amount is missing for "
                        f"{currency} record."
                    ),
                    recommended_action=(
                        "Obtain the original foreign-currency "
                        "transaction amount and supporting evidence."
                    ),
                )
            )
            continue

        try:
            value = Decimal(amount)
        except InvalidOperation:
            value = None

        if value is None or not value.is_finite():
            issues.append(
                DataQualityIssue(
                    issue_id=issue_id,
                    source_file="tb_uk.csv",
                    record_reference=str(row["nominal_code"]),
                    category="INVALID_FOREIGN_CURRENCY_AMOUNT",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Transaction amount '{amount}' is not "
                        "a valid finite decimal."
                    ),
                    recommended_action=(
                        "Correct the source amount after checking "
                        "the original ledger."
                    ),
                    evidence=amount,
                )
            )

    return issues


def reconcile_subledger_controls(data: dict) -> list[DataQualityIssue]:
    """Compare trade subledger controls with entity trial balances."""

    account_map = {
        ("US", "Accounts receivable (trade)"): ("tb_us", "account_code", "1200"),
        ("US", "Accounts payable (trade)"): ("tb_us", "account_code", "2100"),
        ("UK", "Accounts receivable (trade)"): ("tb_uk", "nominal_code", "1100"),
        ("UK", "Accounts payable (trade)"): ("tb_uk", "nominal_code", "2100"),
        ("IN", "Accounts receivable (trade)"): ("tb_in", "ledger_code", "IN-AR"),
        ("IN", "Accounts payable (trade)"): ("tb_in", "ledger_code", "IN-AP"),
    }

    issues = []
    controls = data["subledger_controls"]

    for index, control in controls.iterrows():
        entity = str(control["entity_id"]).strip()
        ledger = str(control["ledger"]).strip()
        currency = str(control["currency"]).strip()
        key = (entity, ledger)

        if key not in account_map:
            continue

        source_name, account_column, account_code = account_map[key]
        source = data[source_name]

        rows = source[
            source[account_column].astype(str).str.strip()
            == account_code
        ]

        if len(rows) != 1:
            issues.append(
                DataQualityIssue(
                    issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                    source_file=source_name + ".csv",
                    record_reference=f"{entity}:{account_code}",
                    category="SUBLEDGER_ACCOUNT_RECORD_ERROR",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Expected exactly one trial balance record "
                        f"for {entity} account {account_code}; "
                        f"found {len(rows)}."
                    ),
                    recommended_action=(
                        "Investigate the trial balance account "
                        "before completing reconciliation."
                    ),
                )
            )
            continue

        row = rows.iloc[0]

        if entity == "US":
            tb_balance = (
                Decimal(str(row["debit"]))
                - Decimal(str(row["credit"]))
            )

        elif entity == "UK":
            tb_balance = Decimal(str(row["balance"]))

        else:
            amount = Decimal(str(row["amount"]))
            dr_cr = str(row["dr_cr"]).strip().upper()

            if dr_cr == "DR":
                tb_balance = amount
            elif dr_cr == "CR":
                tb_balance = -amount
            else:
                issues.append(
                    DataQualityIssue(
                        issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                        source_file=source_name + ".csv",
                        record_reference=f"{entity}:{account_code}",
                        category="INVALID_DEBIT_CREDIT_INDICATOR",
                        severity="HIGH",
                        status="REVIEW_REQUIRED",
                        description=(
                            f"Invalid debit/credit indicator: {dr_cr}."
                        ),
                        recommended_action=(
                            "Verify the source ledger debit/credit indicator."
                        ),
                    )
                )
                continue

        control_total = Decimal(str(control["control_total"]))

        if not tb_balance.is_finite() or not control_total.is_finite():
            raise ValueError(
                f"Non-finite balance encountered for {entity}:{account_code}"
            )

        difference = abs(tb_balance) - control_total

        if difference != Decimal("0"):
            issues.append(
                DataQualityIssue(
                    issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                    source_file=source_name + ".csv",
                    record_reference=f"{entity}:{account_code}",
                    category="SUBLEDGER_CONTROL_MISMATCH",
                    severity="MEDIUM",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"{ledger} mismatch for {entity} in {currency}. "
                        f"Trial balance: {abs(tb_balance)}, "
                        f"subledger: {control_total}, "
                        f"difference: {difference}."
                    ),
                    recommended_action=(
                        "Investigate the difference against detailed "
                        "subledger transactions and control-account "
                        "postings. Do not post an adjustment without "
                        "supporting evidence."
                    ),
                    evidence=(
                        f"TB={abs(tb_balance)}; "
                        f"Subledger={control_total}; "
                        f"Difference={difference}"
                    ),
                )
            )

    return issues


def validate_intercompany_records(data: dict) -> list[DataQualityIssue]:
    """Convert intercompany reconciliation exceptions into quality issues."""

    reconciliation = reconcile_intercompany(data)
    summary = summarize_intercompany_reconciliation(
        data,
        reconciliation,
    )

    issues = []

    for reference in summary["missing_uk_references"]:
        row = data["intercompany"][
            data["intercompany"]["doc_ref"] == reference
        ].iloc[0]

        issues.append(
            DataQualityIssue(
                issue_id=f"DQ-IC-{reference}",
                source_file="intercompany.csv",
                record_reference=reference,
                category="MISSING_COUNTERPARTY_RECORD",
                severity="HIGH",
                status="REVIEW_REQUIRED",
                description=(
                    f"Invoice {reference} appears in the US register "
                    "but has no corresponding UK record."
                ),
                recommended_action=(
                    "Obtain invoice, service receipt and cut-off "
                    "evidence from both entities. Do not create an "
                    "accrual or elimination adjustment without "
                    "supporting evidence and approval."
                ),
                evidence=(
                    f"Document amount: {row['doc_amount']} "
                    f"{row['doc_currency']}; "
                    f"document date: {row['doc_date']}."
                ),
            )
        )

    return issues

def run_data_quality_checks(data: dict) -> list[DataQualityIssue]:
    """Run the currently implemented source data quality checks."""

    issues = []
    issues.extend(validate_uk_transaction_amounts(data))
    issues.extend(reconcile_subledger_controls(data))
    issues.extend(validate_intercompany_records(data))

    return issues


if __name__ == "__main__":
    from src.data_loader import load_all_sources

    source_data = load_all_sources()
    quality_issues = run_data_quality_checks(source_data)

    print("\nDATA QUALITY CHECK")
    print(f"Total issues identified: {len(quality_issues)}")

    for issue in quality_issues:
        print(
            f"\n{issue.issue_id} | {issue.severity} | "
            f"{issue.status}"
        )
        print(f"Source: {issue.source_file}")
        print(f"Record: {issue.record_reference}")
        print(f"Category: {issue.category}")
        print(f"Description: {issue.description}")
        print(f"Action: {issue.recommended_action}")
