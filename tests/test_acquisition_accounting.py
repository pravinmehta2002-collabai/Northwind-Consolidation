
from decimal import Decimal
from src.trial_balance import build_adjusted_trial_balance
from src.fx_engine import add_account_classification
from src.acquisition_accounting import (
    calculate_india_journal_profit_adjustment,
    calculate_adjusted_post_acquisition_profit,
    calculate_india_fctr,
)

from src.data_loader import load_all_sources
from src.fx_engine import build_fx_lookup
from src.acquisition_accounting import (
    calculate_acquisition_consideration,
    calculate_acquisition_net_assets,
    calculate_goodwill,
    calculate_year_end_goodwill,
    calculate_post_acquisition_profit,
)


def get_test_data():
    data = load_all_sources()
    fx_lookup = build_fx_lookup(data["fx_rates"])
    return data, fx_lookup


def test_acquisition_consideration():
    _, fx_lookup = get_test_data()

    result = calculate_acquisition_consideration(fx_lookup)

    assert result["consideration_inr"] == Decimal("690000000")
    assert result["consideration_usd"] == (
        Decimal("690000000") / Decimal("83.39")
    )
    assert result["consideration_gbp"] == Decimal("6543593.06")


def test_acquisition_net_assets_and_ownership():
    result = calculate_acquisition_net_assets()

    assert result["net_assets_inr"] == Decimal("678000000")
    assert result["parent_share_net_assets_inr"] == Decimal("542400000.0")
    assert result["nci_net_assets_inr"] == Decimal("135600000.0")
    assert result["ownership_pct"] == Decimal("0.8")
    assert result["nci_pct"] == Decimal("0.2")


def test_acquisition_goodwill():
    _, fx_lookup = get_test_data()

    result = calculate_goodwill(fx_lookup)

    assert result["goodwill_inr"] == Decimal("147600000.0")
    assert result["goodwill_gbp_at_acquisition"] == Decimal("1399759.91")
    assert result["goodwill_gbp_unrounded"] > Decimal("0")


def test_year_end_goodwill_translation():
    _, fx_lookup = get_test_data()

    result = calculate_year_end_goodwill(fx_lookup)

    assert result["goodwill_gbp_at_year_end"] == Decimal("1375815.07")

    expected_movement = (
        result["goodwill_gbp_at_year_end"]
        - result["goodwill_gbp_at_acquisition"]
    )

    # Movement is calculated using unrounded values.
    acquisition = calculate_goodwill(fx_lookup)
    closing = result["goodwill_gbp_at_year_end"]

    assert result["goodwill_translation_movement_gbp"] == (
        (Decimal("147600000") / Decimal("85.62") / Decimal("1.2530"))
        - acquisition["goodwill_gbp_unrounded"]
    ).quantize(Decimal("0.01"))

    assert expected_movement < Decimal("0")


def test_post_acquisition_profit_allocation():
    data, fx_lookup = get_test_data()

    result = calculate_post_acquisition_profit(data, fx_lookup)

    assert result["translated_rows"] == 48
    assert result["post_acquisition_profit_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("389640.03")

    assert result["parent_share_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("311712.02")

    assert result["nci_share_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("77928.01")

    assert result["total_allocated_gbp"] == (
        result["post_acquisition_profit_gbp"]
    )


def get_adjusted_india_test_data():
    data, fx_lookup = get_test_data()
    adjusted_tb = build_adjusted_trial_balance(data)
    adjusted_tb = add_account_classification(
        adjusted_tb,
        data["group_coa"],
    )
    return data, fx_lookup, adjusted_tb


def test_india_journal_profit_adjustment():
    _, fx_lookup, adjusted_tb = get_adjusted_india_test_data()

    result = calculate_india_journal_profit_adjustment(
        adjusted_tb,
        fx_lookup,
    )

    assert result["journal_adjustment_inr"] == Decimal("-9200000.00")
    assert result["journal_adjustment_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("-85349.72")
    assert result["journal_count"] == 5


def test_adjusted_post_acquisition_profit():
    data, fx_lookup, adjusted_tb = get_adjusted_india_test_data()

    result = calculate_adjusted_post_acquisition_profit(
        data,
        adjusted_tb,
        fx_lookup,
    )

    assert result["adjusted_post_acquisition_profit_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("304290.31")

    assert result["parent_share_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("243432.25")

    assert result["nci_share_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("60858.06")


def test_india_fctr_calculation_and_allocation():
    data, fx_lookup, adjusted_tb = get_adjusted_india_test_data()

    result = calculate_india_fctr(
        adjusted_tb,
        data,
        fx_lookup,
    )

    assert result["closing_net_assets_inr"] == Decimal("710800000.00")

    assert result["net_assets_translation_gbp"] == Decimal("-108544.12")

    assert result["goodwill_translation_movement_gbp"] == Decimal("-23944.83")

    assert result["total_india_translation_difference_gbp"] == (
        Decimal("-132488.95")
    )

    assert result["parent_fctr_gbp"] == Decimal("-110780.13")
    assert result["nci_fctr_gbp"] == Decimal("-21708.82")

    assert (
        result["parent_fctr_gbp"] + result["nci_fctr_gbp"]
        == result["total_india_translation_difference_gbp"]
    )

    assert result["journal_count_included"] == 5

    assert result["journal_approval_status"] == (
        "VALIDATION_CLEAR_NOT_FORMALLY_APPROVED"
    )
