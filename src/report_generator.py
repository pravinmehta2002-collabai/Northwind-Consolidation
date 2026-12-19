
"""Generate reproducible Northwind FY2024 consolidation review reports."""

import json
from decimal import Decimal
from dataclasses import asdict
from pathlib import Path
import pandas as pd
import subprocess
import sys
from src.audit_trail import write_audit_manifest
from src.config import OUTPUT_DIR
from src.consolidation_workflow import build_consolidation_review_pack
from src.data_loader import load_all_sources


def generate_reports():
    data = load_all_sources()
    # Refresh the independent Stage 2 data-quality inspection.
    project_root = Path(__file__).resolve().parent.parent

    subprocess.run(
        [sys.executable, str(project_root / "inspect_inputs.py")],
        cwd=project_root,
        check=True,
    )
    result = build_consolidation_review_pack(data)

    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)


    # Assignment deliverable: current issues with source references and actions.
    register_path = output_dir / "data_quality_register.json"

    with register_path.open("r", encoding="utf-8") as file:
        register = json.load(file)

    issue_details = {
        "DQ-10": {
            "affected_amount": {"value": "40000.00", "currency": "SGD"},
            "system_action": "BLOCKED",
        },
        "DQ-11": {
            "affected_amount": {"value": "629840.00", "currency": "USD"},
            "system_action": "FLAGGED",
        },
        "DQ-01": {
            "affected_amount": {"value": "180000.00", "currency": "GBP"},
            "system_action": "BLOCKED",
        },
        "DQ-02": {
            "affected_amount": {"value": "1200.00", "currency": "USD"},
            "system_action": "BLOCKED",
            "disposition": "REJECTED",
        },
        "DQ-06": {
            "affected_amount": None,
            "system_action": "BLOCKED",
        },
        "DQ-05A": {
            "affected_amount": {"value": "48000.00", "currency": "USD"},
            "system_action": "FLAGGED",
        },
        "DQ-03": {
            "affected_amount": {"value": "540000.00", "currency": "INR"},
            "system_action": "BLOCKED",
        },
        "DQ-04": {
            "affected_amount": {"value": "22000.00", "currency": "USD"},
            "system_action": "BLOCKED",
            "disposition": "REJECTED",
        },
        "DQ-05B": {
            "affected_amount": {"value": "48000.00", "currency": "USD"},
            "system_action": "FLAGGED",
        },
        "DQ-07": {
            "affected_amount": {"value": "10160.00", "currency": "USD"},
            "system_action": "FLAGGED",
        },
        "DQ-08": {
            "affected_amount": {"value": "45000.00", "currency": "GBP"},
            "system_action": "FLAGGED",
        },
        "DQ-09": {
            "affected_amount": {"value": "45000.00", "currency": "GBP"},
            "system_action": "FLAGGED",
        },
    }

    assignment_issues = []

    for issue in register["issues"]:
        details = issue_details.get(issue["id"], {
            "affected_amount": None,
            "system_action": "FLAGGED",
        })

        assignment_issues.append({
            "id": issue["id"],
            "severity": issue["severity"],
            "source_file": issue["file"],
            "source_location": issue["location"],
            "finding": issue["finding"],
            "impact": issue["impact"],
            "affected_amount": details["affected_amount"],
            "system_action": details["system_action"],
            "disposition": details.get("disposition", "NOT_REJECTED"),
            "proposed_action": issue["proposed_action"],
        })

    with (output_dir / "issues.json").open("w", encoding="utf-8") as file:
        json.dump(assignment_issues, file, indent=4)


    # Assignment deliverable: consolidated trial balance with source traceability.
    # Round only the exported report; preserve full precision in calculations.
    consolidated_tb_export = (
        result["draft_group_trial_balance"]["consolidated_tb"].copy()
    )

    amount_columns = [
        "debit_gbp_unrounded",
        "credit_gbp_unrounded",
        "net_balance_gbp_unrounded",
    ]

    for column in amount_columns:
        consolidated_tb_export[column] = (
            consolidated_tb_export[column].map(
                lambda value: format(value, ".2f") if value is not None else value
            )
        )

    consolidated_tb_export = consolidated_tb_export.rename(
        columns={
            "debit_gbp_unrounded": "debit_gbp",
            "credit_gbp_unrounded": "credit_gbp",
            "net_balance_gbp_unrounded": "net_balance_gbp",
        }
    )

    consolidated_tb_export.to_csv(
        output_dir / "consolidated_tb.csv",
        index=False,
        float_format="%.2f"
    )

    # Assignment deliverable: proposed elimination entries with source references.
    eliminations_export = result["proposed_journals"].copy()

    for column in ["debit", "credit"]:
        eliminations_export[column] = eliminations_export[column].map(
            lambda value: format(value, ".2f")
            if pd.notna(value) else value
        )

    eliminations_export.to_csv(
        output_dir / "eliminations.csv",
        index=False,
    )

    # 1. Draft translated group trial balance.
    consolidated_tb_export.to_csv(
        output_dir / "draft_group_trial_balance.csv",
        index=False,
        float_format="%.2f"
    )

    # 2. Entity-level translated trial balance.
    translated_tb_export = result["translated_trial_balance"].copy()

    for column in ["debit_gbp_unrounded", "credit_gbp_unrounded"]:
        translated_tb_export[column] = translated_tb_export[column].map(
            lambda value: format(value, ".2f") if value is not None else value
        )

    translated_tb_export = translated_tb_export.rename(
        columns={
            "debit_gbp_unrounded": "debit_gbp",
            "credit_gbp_unrounded": "credit_gbp",
        }
    )

    translated_tb_export.to_csv(
        output_dir / "translated_entity_trial_balance.csv",
        index=False,
    )

    # 3. Translation exceptions.
    result["translation_exceptions"].to_csv(
        output_dir / "translation_exceptions.csv",
        index=False,
    )

    # 4. Proposed consolidation journals.
    proposed_journals_export = result["proposed_journals"].copy()

    for column in ["debit", "credit"]:
        proposed_journals_export[column] = proposed_journals_export[column].map(
            lambda value: format(value, ".2f")
            if pd.notna(value) else value
        )

    proposed_journals_export.to_csv(
        output_dir / "proposed_consolidation_journals.csv",
        index=False,
    )

    # 5. Translation reconciliation.
    result["translation_reconciliation"].to_csv(
        output_dir / "translation_reconciliation.csv",
        index=False,
    )


    # 6. Draft profit and loss statement.
    group_tb = result["draft_group_trial_balance"]["consolidated_tb"]

    pl_accounts = group_tb[
        group_tb["account_type"].isin(["Revenue", "Expense"])
    ].copy()

    revenue_total = Decimal("0.00")
    expense_total = Decimal("0.00")
    pl_lines = []

    for _, row in pl_accounts.iterrows():
        debit = Decimal(str(row["debit_gbp_unrounded"]))
        credit = Decimal(str(row["credit_gbp_unrounded"]))
        net_balance = Decimal(str(row["net_balance_gbp_unrounded"]))

        if row["account_type"] == "Revenue":
            amount = credit - debit
            revenue_total += amount
        else:
            amount = debit - credit
            expense_total += amount

        pl_lines.append({
            "account_code": str(row["group_account_code"]),
            "account_name": str(row["group_account_name"]),
            "account_type": str(row["account_type"]),
            "amount_gbp": str(amount.quantize(Decimal("0.01"))),
            "source_rows": json.loads(row["source_rows"]),
            "source_row_count": int(row["source_row_count"]),
        })

    draft_profit = revenue_total - expense_total

    profit_and_loss = {
        "statement": "Draft consolidated profit and loss",
        "period": "FY2024",
        "presentation_currency": "GBP",
        "status": "DRAFT_NOT_FINAL",
        "revenue_gbp": str(revenue_total.quantize(Decimal("0.01"))),
        "expenses_gbp": str(expense_total.quantize(Decimal("0.01"))),
        "draft_profit_gbp": str(draft_profit.quantize(Decimal("0.01"))),
        "accounts": pl_lines,
        "limitations": [
            "Proposed consolidation journals are not approved or posted.",
            "Intercompany management fee elimination remains review-required.",
            "The intercompany FX residual and UK payable remeasurement remain proposed adjustments.",
            "The unmatched USD 10,160 intercompany invoice remains unresolved.",
            "This draft profit is not a final group profit figure.",
        ],
    }

    with (output_dir / "profit_and_loss.json").open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(profit_and_loss, file, indent=4)

    #. Draft consolidated balance sheet.
    bs_accounts = group_tb[
        group_tb["account_type"].isin(["Asset", "Liability", "Equity"])
    ].copy()

    asset_total = Decimal("0.00")
    liability_total = Decimal("0.00")
    equity_total = Decimal("0.00")
    bs_lines = []

    for _, row in bs_accounts.iterrows():
        debit = Decimal(str(row["debit_gbp_unrounded"]))
        credit = Decimal(str(row["credit_gbp_unrounded"]))

        if row["account_type"] == "Asset":
            amount = debit - credit
            asset_total += amount
        elif row["account_type"] == "Liability":
            amount = credit - debit
            liability_total += amount
        else:
            amount = credit - debit
            equity_total += amount

        source_rows = row["source_rows"]
        if isinstance(source_rows, str):
            source_rows = json.loads(source_rows)

        bs_lines.append({
            "account_code": str(row["group_account_code"]),
            "account_name": str(row["group_account_name"]),
            "account_type": str(row["account_type"]),
            "balance_gbp": str(amount.quantize(Decimal("0.01"))),
            "source_rows": source_rows,
            "source_row_count": int(row["source_row_count"]),
        })

    balance_difference = asset_total - liability_total - equity_total

    balance_sheet = {
        "statement": "Draft consolidated balance sheet",
        "period": "FY2024",
        "presentation_currency": "GBP",
        "status": "DRAFT_NOT_FINAL",
        "assets_gbp": str(asset_total.quantize(Decimal("0.01"))),
        "liabilities_gbp": str(liability_total.quantize(Decimal("0.01"))),
        "equity_gbp": str(equity_total.quantize(Decimal("0.01"))),
        "balance_difference_gbp": str(
            balance_difference.quantize(Decimal("0.01"))
        ),
        "accounts": bs_lines,
        "limitations": [
            "The draft group trial balance excludes untranslated and blocked rows.",
            "Goodwill and non-controlling interest closing balances are not fully reflected in this draft trial balance.",
            "Historical equity translation rates remain unresolved.",
            "The UK deferred income mapping issue remains blocked.",
            "The UK SGD bank balance cannot be translated without a closing exchange rate.",
            "Proposed consolidation journals have not been approved or posted.",
            "The India investment balance requires reconciliation.",
            "This draft balance sheet is not a final or balanced group statement.",
        ],
    }

    with (output_dir / "balance_sheet.json").open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(balance_sheet, file, indent=4)

        # 8. Draft consolidated statement of changes in equity.

    prior_equity = data["prior_year_group"]
    india_fctr = result["india_fctr"]
    acquisition = result["acquisition_elimination"]

    equity_lines = []

    # Opening group equity balances.
    opening_total = Decimal("0.00")

    for _, row in prior_equity.iterrows():
        amount = Decimal(str(row["amount_gbp"]))
        opening_total += amount

        equity_lines.append({
            "type": "OPENING_BALANCE",
            "account_code": str(row["group_account"]),
            "account_name": str(row["account_name"]),
            "amount_gbp": str(amount.quantize(Decimal("0.01"))),
            "status": "SOURCE_OPENING_BALANCE",
            "source_file": "prior_year_group.csv",
            "as_of": str(row["as_of"]),
        })

    # Proposed acquisition-date NCI recognition.
    acquisition_nci = Decimal(str(acquisition["nci_gbp"]))

    equity_lines.append({
        "type": "PROPOSED_ACQUISITION_MOVEMENT",
        "account_code": "3400",
        "account_name": "Non-controlling interest",
        "amount_gbp": str(acquisition_nci.quantize(Decimal("0.01"))),
        "status": acquisition["approval_status"],
        "source_file": "acquisition_note.md",
        "source_reference": "CON-IND-ACQ-001-L5",
    })

    # India post-acquisition profit allocation.
    india_profit = Decimal(
        str(india_fctr["adjusted_post_acquisition_profit_gbp"])
    )

    parent_profit_share = india_profit * Decimal("0.80")
    nci_profit_share = india_profit * Decimal("0.20")

    equity_lines.extend([
        {
            "type": "POST_ACQUISITION_PROFIT",
            "account_code": "3200",
            "account_name": "Retained earnings attributable to owners",
            "amount_gbp": str(
                parent_profit_share.quantize(Decimal("0.01"))
            ),
            "status": india_fctr["journal_approval_status"],
            "source_reference": "India post-acquisition profit; 80% parent share",
        },
        {
            "type": "POST_ACQUISITION_PROFIT",
            "account_code": "3400",
            "account_name": "Non-controlling interest",
            "amount_gbp": str(
                nci_profit_share.quantize(Decimal("0.01"))
            ),
            "status": india_fctr["journal_approval_status"],
            "source_reference": "India post-acquisition profit; 20% NCI share",
        },
    ])

    # India foreign currency translation reserve movements.
    parent_fctr = Decimal(str(india_fctr["parent_fctr_gbp"]))
    nci_fctr = Decimal(str(india_fctr["nci_fctr_gbp"]))

    equity_lines.extend([
        {
            "type": "FOREIGN_CURRENCY_TRANSLATION",
            "account_code": "3300",
            "account_name": "Translation reserve attributable to owners",
            "amount_gbp": str(parent_fctr.quantize(Decimal("0.01"))),
            "status": india_fctr["journal_approval_status"],
            "source_reference": "India parent FCTR",
        },
        {
            "type": "FOREIGN_CURRENCY_TRANSLATION",
            "account_code": "3400",
            "account_name": "NCI share of translation difference",
            "amount_gbp": str(nci_fctr.quantize(Decimal("0.01"))),
            "status": india_fctr["journal_approval_status"],
            "source_reference": "India NCI FCTR",
        },
    ])

    changes_in_equity = {
        "statement": "Draft consolidated statement of changes in equity",
        "period": "FY2024",
        "presentation_currency": "GBP",
        "status": "DRAFT_NOT_FINAL",
        "opening_group_equity_gbp": str(
            opening_total.quantize(Decimal("0.01"))
        ),
        "movements": equity_lines,
        "closing_group_equity_gbp": None,
        "closing_group_equity_reason": (
            "Final group closing equity cannot be established until "
            "proposed journals, unresolved translation exceptions, "
            "and group profit attribution are reviewed and approved."
        ),
        "limitations": [
            "India acquisition-date NCI is proposed and not posted.",
            "India post-acquisition profit allocation is not formally approved.",
            "India FCTR movements are not formally approved.",
            "India movements are components, not a complete group equity reconciliation.",
            "Closing group equity is therefore not reported as a final figure.",
        ],
    }

    with (output_dir / "changes_in_equity.json").open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(changes_in_equity, file, indent=4)

        # 9. Required PSM control figures.

    india_post_profit = Decimal(
        str(india_fctr["adjusted_post_acquisition_profit_gbp"])
    )

    control_figures = {
        "group_revenue": {
            "value_gbp": None,
            "draft_pre_elimination_gbp": str(
                revenue_total.quantize(Decimal("0.01"))
            ),
            "reason": (
                "Final group revenue is not established because "
                "proposed eliminations and unresolved mapping issues "
                "remain unapproved."
            ),
        },
        "group_profit": {
            "value_gbp": None,
            "draft_pre_final_adjustments_gbp": str(
                draft_profit.quantize(Decimal("0.01"))
            ),
            "reason": (
                "Draft profit excludes final approved consolidation "
                "adjustments and unresolved exceptions."
            ),
        },
        "profit_owners": {
            "value_gbp": None,
            "india_component_gbp": str(
                (india_post_profit * Decimal("0.80")).quantize(
                    Decimal("0.01")
                )
            ),
            "reason": "Final group profit attributable to owners is not established.",
        },
        "profit_nci": {
            "value_gbp": None,
            "india_component_gbp": str(
                (india_post_profit * Decimal("0.20")).quantize(
                    Decimal("0.01")
                )
            ),
            "reason": "Final group profit attributable to NCI is not established.",
        },
        "nci_closing": {
            "value_gbp": None,
            "india_component_gbp": "1325107.53",
            "reason": (
                "India-only calculated closing NCI; acquisition "
                "and related movements remain unapproved."
            ),
        },
        "goodwill_closing": {
            "value_gbp": None,
            "india_component_gbp": "1375815.08",
            "reason": (
                "India-only translated closing goodwill; not a "
                "verified final group goodwill balance."
            ),
        },
        "translation_reserve_movement": {
            "value_gbp": None,
            "india_parent_fctr_gbp": str(
                parent_fctr.quantize(Decimal("0.01"))
            ),
            "india_nci_fctr_gbp": str(
                nci_fctr.quantize(Decimal("0.01"))
            ),
            "reason": (
                "India FCTR components only; full group translation "
                "reserve movement is not established."
            ),
        },
        "total_assets": {
            "value_gbp": None,
            "draft_gbp": str(asset_total.quantize(Decimal("0.01"))),
            "reason": (
                "Draft translated balance excludes unresolved "
                "translation exceptions and unposted consolidation journals."
            ),
        },
        "total_equity": {
            "value_gbp": None,
            "draft_gbp": str(equity_total.quantize(Decimal("0.01"))),
            "reason": (
                "Draft translated equity excludes complete acquisition, "
                "NCI and translation reserve movements."
            ),
        },
        "intercompany_difference": {
            "matched_invoice_usd": str(
                result["intercompany_balance_elimination"]["matched_usd"]
            ),
            "unmatched_invoice_usd": str(
                result["intercompany_balance_elimination"]["unmatched_usd"]
            ),
            "pnl_elimination_residual_gbp": "2124.83",
            "uk_payable_remeasurement_gbp": str(
                result["intercompany_balance_elimination"][
                    "uk_remeasurement_gbp"
                ].quantize(Decimal("0.01"))
            ),
            "uk_ar_subledger_mismatch_gbp": "45000.00",
            "uk_ap_subledger_mismatch_gbp": "45000.00",
            "reason": (
                "These are separate reconciliation causes and must "
                "not be added together as one net intercompany difference."
            ),
        },
        "sgd_bank_gbp": {
            "value_gbp": None,
            "source_amount_sgd": "40000.00",
            "reason": "GBP/SGD closing rate is unavailable; translation is blocked.",
        },
        "journals": {
            "posted": 0,
            "rejected": 2,
            "held_for_review": 3,
            "validation_clear_not_formally_approved": 15,
            "proposed_consolidation_journals": int(
                result["proposed_journal_count"]
            ),
            "proposed_consolidation_journal_lines": int(
                len(result["proposed_journals"])
            ),
        },
    }

    with (output_dir / "control_figures_psm.json").open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(control_figures, file, indent=4)


    # 6. India acquisition and FCTR calculations.
    with open(
        output_dir / "india_acquisition_fctr.json",
        "w",
        encoding="utf-8",
    ) as file:
        acquisition = result["acquisition_elimination"]

        json.dump(
            {
                "acquisition_elimination": {
                    "journal_rows": acquisition["journal_rows"].to_dict(
                        orient="records"
                    ),
                    "debit_total": str(acquisition["debit_total"]),
                    "credit_total": str(acquisition["credit_total"]),
                    "goodwill_gbp": str(acquisition["goodwill_gbp"]),
                    "nci_gbp": str(acquisition["nci_gbp"]),
                    "approval_status": acquisition["approval_status"],
                },
                "india_fctr": result["india_fctr"],
            },
            file,
            indent=4,
            default=str,
        )

    # 7. Data-quality issues from the current workflow.
    with open(
        output_dir / "consolidation_data_quality_issues.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            [asdict(issue) for issue in result["data_quality_issues"]],
            file,
            indent=4,
            default=str,
        )

    # 8. Human-readable consolidation status.
    fctr = result["india_fctr"]
    group_tb = result["draft_group_trial_balance"]

    summary = [
        "# Northwind FY2024 Consolidation Review Pack",
        "",
        "Generated by `src/report_generator.py`.",
        "",
        f"- Overall status: **{result['status']}**",
        f"- Posting status: **{result['posting_status']}**",
        f"- Adjusted trial balance rows: {len(result['adjusted_trial_balance'])}",
        f"- Translated trial balance rows: {len(result['translated_trial_balance'])}",
        f"- Successfully translated rows: {group_tb['translated_row_count']}",
        f"- Translation exceptions: {group_tb['exception_row_count']}",
        f"- Validation-clear journals included in working TB: {result['validation_clear_journal_count']}",
        f"- Proposed consolidation journals: {result['proposed_journal_count']}",
        f"- Proposed journal lines: {len(result['proposed_journals'])}",
        f"- Data-quality issues: {len(result['data_quality_issues'])}",
        "",
        "## India acquisition and translation",
        "",
        f"- Closing net assets (INR): {fctr['closing_net_assets_inr']}",
        f"- Adjusted post-acquisition profit (GBP): {fctr['adjusted_post_acquisition_profit_gbp']}",
        f"- Total India translation difference (GBP): {fctr['total_india_translation_difference_gbp']}",
        f"- Parent FCTR (GBP): {fctr['parent_fctr_gbp']}",
        f"- NCI FCTR (GBP): {fctr['nci_fctr_gbp']}",
        "",
        "## Important review limitations",
        "",
        "- Proposed journals are not approved or posted.",
        "- The 15 validation-clear source journals have not received formal approval.",
        "- UK deferred income mapping of GBP 180,000 remains blocked for human review.",
        "- Historical-rate evidence for certain equity balances remains outstanding.",
        "- UK historical acquisition support is not available in the supplied inputs.",
        "- The unmatched USD 10,160 intercompany invoice requires supporting evidence.",
        "- The UK SGD bank balance cannot be remeasured without an authoritative closing rate.",
        "- The draft translated group trial balance is not a finalized or balanced consolidated trial balance.",
        "",
        "## Generated files",
        "",
        "- `draft_group_trial_balance.csv`",
        "- `translated_entity_trial_balance.csv`",
        "- `translation_exceptions.csv`",
        "- `proposed_consolidation_journals.csv`",
        "- `translation_reconciliation.csv`",
        "- `india_acquisition_fctr.json`",
        "- `consolidation_data_quality_issues.json`",
        "",
    ]

    (output_dir / "consolidation_review_summary.md").write_text(
        "\n".join(summary),
        encoding="utf-8",
    )

    audit_path = write_audit_manifest(
        result,
        [
            "consolidated_tb.csv",
            "eliminations.csv",
            "draft_group_trial_balance.csv",
            "translated_entity_trial_balance.csv",
            "translation_exceptions.csv",
            "proposed_consolidation_journals.csv",
            "translation_reconciliation.csv",
            "india_acquisition_fctr.json",
            "profit_and_loss.json",
            "balance_sheet.json",
            "changes_in_equity.json",
            "control_figures_psm.json",
            "consolidation_data_quality_issues.json",
            "issues.json",
            "consolidation_review_summary.md",
        ],
    )

    print("Audit manifest:", audit_path.name)
    print("CONSOLIDATION REPORTS GENERATED")
    print("Output folder:", output_dir.resolve())
    print("Report files included in manifest: 15")
    print("Data-quality register refreshed by inspect_inputs.py.")
    print("Status:", result["status"])
    print("Posting:", result["posting_status"])


if __name__ == "__main__":
    generate_reports()
