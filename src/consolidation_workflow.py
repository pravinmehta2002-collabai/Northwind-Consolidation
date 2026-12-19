
"""Orchestration for the Northwind FY2024 consolidation review pack.

This workflow prepares draft reports and proposed journals.
It does not approve or post any journal.
"""

import pandas as pd

from src.trial_balance import build_adjusted_trial_balance
from src.fx_engine import (
    add_account_classification,
    build_fx_lookup,
)
from src.consolidation_engine import (
    translate_entity_trial_balance,
    build_translation_reconciliation,
    build_intercompany_pnl_elimination,
    build_uk_payable_remeasurement_journal,
    build_india_acquisition_elimination,
    build_intercompany_balance_elimination,
    build_consolidated_trial_balance,
)
from src.acquisition_accounting import calculate_india_fctr
from src.data_quality import run_data_quality_checks


def build_consolidation_review_pack(data: dict) -> dict:
    """Build an integrated, review-only consolidation output."""

    # 1. Prepare adjusted and classified entity trial balances.
    adjusted_tb = build_adjusted_trial_balance(data)
    adjusted_tb = add_account_classification(
        adjusted_tb,
        data["group_coa"],
    )

    # 2. Translate entity balances into GBP.
    fx_lookup = build_fx_lookup(data["fx_rates"])
    translated_tb = translate_entity_trial_balance(
        adjusted_tb,
        fx_lookup,
    )

    # 3. Build draft translated group trial balance.
    group_tb = build_consolidated_trial_balance(translated_tb)

    # 4. Build translation reconciliation.
    translation_reconciliation = build_translation_reconciliation(
        translated_tb
    )

    # 5. Prepare proposed consolidation journals.
    acquisition_elimination = build_india_acquisition_elimination(
        fx_lookup
    )

    intercompany_pnl = build_intercompany_pnl_elimination(
        data,
        fx_lookup,
    )

    uk_remeasurement = build_uk_payable_remeasurement_journal(
        adjusted_tb,
        fx_lookup,
    )

    intercompany_balance = build_intercompany_balance_elimination(
        data,
        translated_tb,
        fx_lookup,
    )

    # 6. Calculate India's post-acquisition translation reserve.
    india_fctr = calculate_india_fctr(
        adjusted_tb,
        data,
        fx_lookup,
    )

    # 7. Collect data-quality exceptions.
    data_quality_issues = run_data_quality_checks(data)

    # 8. Combine proposed journals into one review table.
    journal_sections = [
        ("INDIA_ACQUISITION", acquisition_elimination),
        ("INTERCOMPANY_PNL", intercompany_pnl),
        ("UK_FX_REMEASUREMENT", uk_remeasurement),
        ("INTERCOMPANY_BALANCE", intercompany_balance),
    ]

    journal_frames = []

    for category, result in journal_sections:
        rows = result["journal_rows"].copy()

        if not rows.empty:
            rows["journal_category"] = category
            journal_frames.append(rows)

    if journal_frames:
        proposed_journals = pd.concat(
            journal_frames,
            ignore_index=True,
            sort=False,
        )
    else:
        proposed_journals = pd.DataFrame()

    return {
        "status": "CONSOLIDATION_REVIEW_REQUIRED",
        "posting_status": "NO_JOURNALS_POSTED",
        "adjusted_trial_balance": adjusted_tb,
        "translated_trial_balance": translated_tb,
        "draft_group_trial_balance": group_tb,
        "translation_reconciliation": translation_reconciliation,
        "translation_exceptions": group_tb["translation_exceptions"],
        "proposed_journals": proposed_journals,
        "acquisition_elimination": acquisition_elimination,
        "intercompany_pnl_elimination": intercompany_pnl,
        "uk_payable_remeasurement": uk_remeasurement,
        "intercompany_balance_elimination": intercompany_balance,
        "india_fctr": india_fctr,
        "data_quality_issues": data_quality_issues,
        "validation_clear_journal_count": (
            adjusted_tb.loc[
            adjusted_tb["journal_id"].fillna("").astype(str).str.strip().ne(""),
            "journal_id",
        ].nunique()
        ),
        "proposed_journal_count": (
            proposed_journals["journal_id"].nunique()
            if not proposed_journals.empty
            else 0
        ),
    }
