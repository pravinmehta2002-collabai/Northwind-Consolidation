
"""Acquisition accounting calculations for Northwind India."""

from decimal import Decimal
import pandas as pd

from src.config import (
    INDIA_ACQUISITION_DATE,
    INDIA_OWNERSHIP_PERCENTAGE,
    INDIA_NCI_PERCENTAGE,
)

from src.fx_engine import (
    get_fx_rate,
    round_currency,
    split_india_monthly_pl,
    translate_india_post_acquisition_pl,
    allocate_india_profit,
)


# Acquisition facts supported by acquisition_note.md.
ACQUISITION_CONSIDERATION_INR = Decimal("690000000")
ACQUISITION_SHARE_CAPITAL_INR = Decimal("250000000")
ACQUISITION_OPENING_RESERVES_INR = Decimal("410000000")
ACQUISITION_PRE_ACQUISITION_PROFIT_INR = Decimal("18000000")

ACQUISITION_NET_ASSETS_INR = (
    ACQUISITION_SHARE_CAPITAL_INR
    + ACQUISITION_OPENING_RESERVES_INR
    + ACQUISITION_PRE_ACQUISITION_PROFIT_INR
)


def get_acquisition_fx_rates(fx_lookup: dict) -> dict:
    """Return the acquisition-date spot rates needed for India."""

    usd_inr_spot = get_fx_rate(
        fx_lookup,
        "USD",
        "INR",
        "spot",
    )

    gbp_usd_spot = get_fx_rate(
        fx_lookup,
        "GBP",
        "USD",
        "spot",
    )

    if usd_inr_spot <= 0 or gbp_usd_spot <= 0:
        raise ValueError("Acquisition-date FX rates must be positive.")

    gbp_inr_spot = usd_inr_spot * gbp_usd_spot

    return {
        "usd_inr_spot": usd_inr_spot,
        "gbp_usd_spot": gbp_usd_spot,
        "gbp_inr_spot": gbp_inr_spot,
    }


def calculate_acquisition_consideration(
    fx_lookup: dict,
) -> dict:
    """Translate the INR acquisition consideration into USD and GBP."""

    rates = get_acquisition_fx_rates(fx_lookup)

    consideration_usd = (
        ACQUISITION_CONSIDERATION_INR
        / rates["usd_inr_spot"]
    )

    consideration_gbp = (
        consideration_usd
        / rates["gbp_usd_spot"]
    )

    return {
        "consideration_inr": ACQUISITION_CONSIDERATION_INR,
        "consideration_usd": consideration_usd,
        "consideration_gbp": round_currency(consideration_gbp),
        "fx_rates": rates,
    }


def calculate_acquisition_net_assets() -> dict:
    """Calculate acquisition-date net assets and ownership allocation."""

    ownership = (
    Decimal(str(INDIA_OWNERSHIP_PERCENTAGE))
    / Decimal("100")
    )
    nci_pct = (
        Decimal(str(INDIA_NCI_PERCENTAGE))
        / Decimal("100")
    )

    if ownership <= 0 or ownership >= 1:
        raise ValueError("Parent ownership must be between 0 and 1.")

    if nci_pct <= 0 or nci_pct >= 1:
        raise ValueError("NCI percentage must be between 0 and 1.")

    if ownership + nci_pct != Decimal("1"):
        raise ValueError("Parent ownership and NCI must total 100%.")

    parent_share_inr = ACQUISITION_NET_ASSETS_INR * ownership
    nci_inr = ACQUISITION_NET_ASSETS_INR * nci_pct

    return {
        "acquisition_date": INDIA_ACQUISITION_DATE,
        "net_assets_inr": ACQUISITION_NET_ASSETS_INR,
        "share_capital_inr": ACQUISITION_SHARE_CAPITAL_INR,
        "opening_reserves_inr": ACQUISITION_OPENING_RESERVES_INR,
        "pre_acquisition_profit_inr": (
            ACQUISITION_PRE_ACQUISITION_PROFIT_INR
        ),
        "ownership_pct": ownership,
        "nci_pct": nci_pct,
        "parent_share_net_assets_inr": parent_share_inr,
        "nci_net_assets_inr": nci_inr,
    }


def calculate_goodwill(
    fx_lookup: dict,
) -> dict:
    """Calculate acquisition-date goodwill in INR, USD and GBP."""

    consideration = calculate_acquisition_consideration(fx_lookup)
    net_assets = calculate_acquisition_net_assets()

    goodwill_inr = (
        consideration["consideration_inr"]
        - net_assets["parent_share_net_assets_inr"]
    )

    if goodwill_inr < 0:
        raise ValueError(
            "Negative goodwill identified. "
            "Review the acquisition accounting."
        )

    rates = consideration["fx_rates"]

    goodwill_usd = goodwill_inr / rates["usd_inr_spot"]
    goodwill_gbp = goodwill_usd / rates["gbp_usd_spot"]

    return {
        "goodwill_inr": goodwill_inr,
        "goodwill_usd": goodwill_usd,
        "goodwill_gbp_unrounded": goodwill_gbp,
        "goodwill_gbp_at_acquisition": round_currency(goodwill_gbp),
    }




def calculate_year_end_goodwill(
    fx_lookup: dict,
) -> dict:
    """Translate INR goodwill at the 31 December closing rate."""

    acquisition_goodwill = calculate_goodwill(fx_lookup)

    usd_inr_closing = get_fx_rate(
        fx_lookup,
        "USD",
        "INR",
        "closing",
    )

    gbp_usd_closing = get_fx_rate(
        fx_lookup,
        "GBP",
        "USD",
        "closing",
    )

    if usd_inr_closing <= 0 or gbp_usd_closing <= 0:
        raise ValueError("Closing FX rates must be positive.")

    goodwill_inr = acquisition_goodwill["goodwill_inr"]

    goodwill_usd_closing = goodwill_inr / usd_inr_closing

    goodwill_gbp_closing = (
        goodwill_usd_closing / gbp_usd_closing
    )

    goodwill_gbp_acquisition = (
        acquisition_goodwill["goodwill_gbp_unrounded"]
    )

    return {
        "goodwill_inr": goodwill_inr,
        "goodwill_usd_at_closing": goodwill_usd_closing,
        "goodwill_gbp_at_acquisition": goodwill_gbp_acquisition,
        "goodwill_gbp_at_year_end": round_currency(
            goodwill_gbp_closing
        ),
        "goodwill_translation_movement_gbp": round_currency(
            goodwill_gbp_closing - goodwill_gbp_acquisition
        ),
    }

def calculate_post_acquisition_profit(data: dict, fx_lookup: dict) -> dict:
    """Translate India's post-acquisition profit and allocate it to Parent/NCI."""

    _, post_acquisition = split_india_monthly_pl(
        data["india_monthly_pl"]
    )

    translated = translate_india_post_acquisition_pl(
        post_acquisition,
        fx_lookup,
    )

    profit_gbp = Decimal("0")

    for amount, dr_cr in zip(
        translated["amount_gbp_unrounded"],
        translated["dr_cr"],
    ):
        direction = str(dr_cr).strip().upper()

        if direction == "CR":
            profit_gbp += Decimal(str(amount))
        elif direction == "DR":
            profit_gbp -= Decimal(str(amount))
        else:
            raise ValueError(
                f"Unsupported debit/credit indicator: {dr_cr}"
            )

    allocation = allocate_india_profit(profit_gbp)

    return {
        "post_acquisition_profit_gbp": profit_gbp,
        "parent_share_gbp": allocation["parent_profit_gbp"],
        "nci_share_gbp": allocation["nci_profit_gbp"],
        "total_allocated_gbp": allocation["total_profit_gbp"],
        "translated_rows": len(translated),
    }


def calculate_india_journal_profit_adjustment(
    adjusted_tb: pd.DataFrame,
    fx_lookup: dict,
) -> dict:
    """Translate validation-clear India journal P&L adjustments to GBP."""

    india_journals = adjusted_tb[
        (adjusted_tb["entity_id"] == "IN")
        & (adjusted_tb["journal_id"].fillna("").astype(str) != "")
    ].copy()

    pnl_rows = india_journals[
        india_journals["account_type"].isin(["Revenue", "Expense"])
    ]

    adjustment_inr = Decimal("0")

    for _, row in pnl_rows.iterrows():
        debit = Decimal(str(row["debit"]))
        credit = Decimal(str(row["credit"]))

        adjustment_inr += credit - debit

    usd_inr_h2 = get_fx_rate(
        fx_lookup, "USD", "INR", "h2_average"
    )
    gbp_usd_h2 = get_fx_rate(
        fx_lookup, "GBP", "USD", "h2_average"
    )

    if usd_inr_h2 <= 0 or gbp_usd_h2 <= 0:
        raise ValueError("H2 average FX rates must be positive.")

    adjustment_gbp = (
        adjustment_inr / usd_inr_h2 / gbp_usd_h2
    )

    return {
        "journal_adjustment_inr": adjustment_inr,
        "journal_adjustment_gbp": adjustment_gbp,
        "journal_count": india_journals["journal_id"].nunique(),
    }


def calculate_adjusted_post_acquisition_profit(
    data: dict,
    adjusted_tb: pd.DataFrame,
    fx_lookup: dict,
) -> dict:
    """Calculate translated post-acquisition profit after clear journals."""

    original = calculate_post_acquisition_profit(data, fx_lookup)

    journal_adjustment = calculate_india_journal_profit_adjustment(
        adjusted_tb,
        fx_lookup,
    )

    adjusted_profit = (
        original["post_acquisition_profit_gbp"]
        + journal_adjustment["journal_adjustment_gbp"]
    )

    allocation = allocate_india_profit(adjusted_profit)

    return {
        "original_profit_gbp": original["post_acquisition_profit_gbp"],
        "journal_adjustment_gbp": journal_adjustment[
            "journal_adjustment_gbp"
        ],
        "adjusted_post_acquisition_profit_gbp": adjusted_profit,
        "parent_share_gbp": allocation["parent_profit_gbp"],
        "nci_share_gbp": allocation["nci_profit_gbp"],
        "journal_count": journal_adjustment["journal_count"],
    }


def calculate_india_fctr(
    adjusted_tb: pd.DataFrame,
    data: dict,
    fx_lookup: dict,
) -> dict:
    """Calculate India's adjusted translation difference and allocate it."""

    india_tb = adjusted_tb[
        adjusted_tb["entity_id"] == "IN"
    ].copy()

    if india_tb.empty:
        raise ValueError("Adjusted India trial balance is empty.")

    if "account_type" not in india_tb.columns:
        raise ValueError(
            "Account classification is required before FCTR calculation."
        )

    balance_sheet = india_tb[
        india_tb["account_type"].isin(["Asset", "Liability"])
    ]

    assets_inr = Decimal("0")
    liabilities_inr = Decimal("0")

    for _, row in balance_sheet.iterrows():
        debit = Decimal(str(row["debit"]))
        credit = Decimal(str(row["credit"]))

        if row["account_type"] == "Asset":
            assets_inr += debit - credit
        else:
            liabilities_inr += credit - debit

    closing_net_assets_inr = assets_inr - liabilities_inr

    acquisition = calculate_acquisition_net_assets()
    acquisition_rates = get_acquisition_fx_rates(fx_lookup)

    acquisition_net_assets_gbp = (
        acquisition["net_assets_inr"]
        / acquisition_rates["gbp_inr_spot"]
    )

    usd_inr_closing = get_fx_rate(
        fx_lookup, "USD", "INR", "closing"
    )
    gbp_usd_closing = get_fx_rate(
        fx_lookup, "GBP", "USD", "closing"
    )

    if usd_inr_closing <= 0 or gbp_usd_closing <= 0:
        raise ValueError("Closing FX rates must be positive.")

    closing_net_assets_gbp = (
        closing_net_assets_inr
        / usd_inr_closing
        / gbp_usd_closing
    )

    post_acquisition = calculate_adjusted_post_acquisition_profit(
        data,
        adjusted_tb,
        fx_lookup,
    )

    net_assets_translation_gbp = (
        closing_net_assets_gbp
        - acquisition_net_assets_gbp
        - post_acquisition["adjusted_post_acquisition_profit_gbp"]
    )

    goodwill = calculate_year_end_goodwill(fx_lookup)
    goodwill_movement_gbp = goodwill[
        "goodwill_translation_movement_gbp"
    ]

    total_translation_difference = round_currency(
        net_assets_translation_gbp + goodwill_movement_gbp
    )

    ownership = acquisition["ownership_pct"]
    nci_percentage = acquisition["nci_pct"]

    parent_fctr = round_currency(
        net_assets_translation_gbp * ownership
        + goodwill_movement_gbp
    )

    # Allocate the rounding residual to NCI so both allocations
    # reconcile exactly to the reported total.
    nci_fctr = (
        total_translation_difference - parent_fctr
    )

    return {
        "closing_net_assets_inr": closing_net_assets_inr,
        "closing_net_assets_gbp": round_currency(
            closing_net_assets_gbp
        ),
        "acquisition_net_assets_gbp": round_currency(
            acquisition_net_assets_gbp
        ),
        "adjusted_post_acquisition_profit_gbp": (
            post_acquisition["adjusted_post_acquisition_profit_gbp"]
        ),
        "net_assets_translation_gbp": round_currency(
            net_assets_translation_gbp
        ),
        "goodwill_translation_movement_gbp": goodwill_movement_gbp,
        "total_india_translation_difference_gbp": (
            total_translation_difference
        ),
        "parent_fctr_gbp": parent_fctr,
        "nci_fctr_gbp": nci_fctr,
        "journal_count_included": post_acquisition["journal_count"],
        "journal_approval_status": (
            "VALIDATION_CLEAR_NOT_FORMALLY_APPROVED"
        ),
    }
