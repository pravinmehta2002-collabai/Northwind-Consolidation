
from src.data_loader import load_all_sources
from decimal import Decimal
from src.trial_balance import build_adjusted_trial_balance
from src.fx_engine import build_fx_lookup, add_account_classification
from src.consolidation_engine import (
    translate_entity_trial_balance,
    build_consolidated_trial_balance,
)


def get_consolidation_result():
    data = load_all_sources()
    fx = build_fx_lookup(data["fx_rates"])

    tb = build_adjusted_trial_balance(data)
    tb = add_account_classification(tb, data["group_coa"])

    translated = translate_entity_trial_balance(tb, fx)

    return build_consolidated_trial_balance(translated)


def test_translated_rows_and_exceptions_are_preserved():
    result = get_consolidation_result()

    assert result["translated_row_count"] == 93
    assert result["exception_row_count"] == 5
    assert len(result["consolidated_tb"]) == 27
    assert len(result["translation_exceptions"]) == 5


def test_consolidated_cash_balance():
    result = get_consolidation_result()
    tb = result["consolidated_tb"]

    cash = tb[tb["group_account_code"] == "1100"].iloc[0]

    assert round(cash["debit_gbp_unrounded"], 2) == Decimal("7810225.90")
    assert cash["credit_gbp_unrounded"] == 0


def test_blocked_and_historical_rows_are_not_included():
    result = get_consolidation_result()
    exceptions = result["translation_exceptions"]

    assert set(exceptions["translation_status"]) == {
        "HISTORICAL_RATE_REVIEW",
        "BLOCKED_MAPPING",
    }

    assert len(
        exceptions[exceptions["translation_status"] == "BLOCKED_MAPPING"]
    ) == 1


def test_proposed_journals_are_not_automatically_posted():
    result = get_consolidation_result()

    assert result["status"] == "DRAFT_TRANSLATED_TB_NOT_FINALIZED"

    assert "approval_status" not in result["consolidated_tb"].columns


def test_consolidated_totals_reconcile_to_account_rows():
    result = get_consolidation_result()
    tb = result["consolidated_tb"]

    assert sum(tb["debit_gbp_unrounded"]) == (
        result["debit_total_gbp_unrounded"]
    )

    assert sum(tb["credit_gbp_unrounded"]) == (
        result["credit_total_gbp_unrounded"]
    )


def test_missing_required_column_is_rejected():
    import pandas as pd
    import pytest

    with pytest.raises(ValueError, match="missing columns"):
        build_consolidated_trial_balance(
            pd.DataFrame({"entity_id": ["US"]})
        )
