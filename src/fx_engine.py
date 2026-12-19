
from decimal import Decimal, ROUND_HALF_UP
import pandas as pd

from src.config import PRESENTATION_CURRENCY


ZERO = Decimal("0")
TWO_DECIMALS = Decimal("0.01")


def to_decimal(value) -> Decimal:
    """Convert a value into Decimal safely."""
    return Decimal(str(value))


def round_currency(value: Decimal) -> Decimal:
    """Round converted amounts to two decimal places."""
    return value.quantize(TWO_DECIMALS, rounding=ROUND_HALF_UP)


def build_fx_lookup(fx_rates):
    """Build a lookup using currency pair and rate type."""

    lookup = {}

    for _, row in fx_rates.iterrows():

        key = (
            row["base_currency"],
            row["quote_currency"],
            row["rate_type"],
        )

        lookup[key] = to_decimal(row["rate"])

    return lookup

def build_group_account_lookup(group_coa):
    """Build a lookup for group account classifications."""

    lookup = {}

    for _, row in group_coa.iterrows():

        account_code = str(row["account_code"]).strip()

        if not account_code:
            continue

        if account_code in lookup:
            raise ValueError(
                f"Duplicate group account code: {account_code}"
            )

        lookup[account_code] = {
            "account_name": str(row["account_name"]).strip(),
            "account_type": str(row["account_type"]).strip(),
        }

    return lookup

def add_account_classification(mapped_tb, group_coa):
    """Add group account names and classifications to mapped trial balances."""

    account_lookup = build_group_account_lookup(group_coa)

    result = mapped_tb.copy()

    result["group_account_code"] = (
        result["group_account_code"].astype("string")
    )

    result["account_type"] = result["group_account_code"].map(
        lambda code: account_lookup.get(code, {}).get("account_type")
    )

    return result

def get_translation_rate_type(entity_id, account_type):
    """Determine the applicable group translation treatment."""

    # UK functional currency is already GBP.
    if entity_id == "UK":
        return "functional"

    if account_type in ("Asset", "Liability"):
        return "closing"

    if account_type in ("Revenue", "Expense"):

        if entity_id == "US":
            return "average"

        if entity_id == "IN":
            return "h2_average"

    if account_type == "Equity":
        return "historical_review"

    return "blocked"

def split_india_monthly_pl(monthly_pl):
    """Separate India pre-acquisition and post-acquisition P&L."""

    data = monthly_pl.copy()

    data["amount"] = data["amount"].apply(to_decimal)

    pre_acquisition = data[
        data["month"].isin(["2024-04", "2024-05", "2024-06"])
    ].copy()

    post_acquisition = data[
        data["month"].isin([
            "2024-07",
            "2024-08",
            "2024-09",
            "2024-10",
            "2024-11",
            "2024-12",
        ])
    ].copy()

    return pre_acquisition, post_acquisition

def translate_india_post_acquisition_pl(post_acquisition, fx_lookup):
    """Translate India's post-acquisition P&L into GBP."""

    data = post_acquisition.copy()

    usd_inr_rate = get_fx_rate(
        fx_lookup,
        "USD",
        "INR",
        "h2_average",
    )

    gbp_usd_rate = get_fx_rate(
        fx_lookup,
        "GBP",
        "USD",
        "h2_average",
    )

    def translate_amount(amount):
        amount = to_decimal(amount)

        # INR -> USD -> GBP
        usd_amount = amount / usd_inr_rate
        gbp_amount = usd_amount / gbp_usd_rate

        # Keep full precision until final reporting.
        return gbp_amount

    data["amount_gbp_unrounded"] = data["amount"].apply(
        translate_amount
    )

    return data


def translate_us_pl(mapped_tb, group_coa, fx_lookup):
    """Translate US FY2024 P&L accounts into GBP."""

    data = add_account_classification(
        mapped_tb,
        group_coa,
    )

    us_pl = data[
        (data["entity_id"] == "US")
        & (data["account_type"].isin(["Revenue", "Expense"]))
    ].copy()

    rate = get_fx_rate(
        fx_lookup,
        "GBP",
        "USD",
        "average",
    )

    us_pl["debit_gbp_unrounded"] = (
        us_pl["debit"].apply(to_decimal) / rate
    )

    us_pl["credit_gbp_unrounded"] = (
        us_pl["credit"].apply(to_decimal) / rate
    )

    return us_pl


def allocate_india_profit(profit_gbp):
    """Allocate India's post-acquisition profit between parent and NCI."""

    from src.config import (
        INDIA_OWNERSHIP_PERCENTAGE,
        INDIA_NCI_PERCENTAGE,
    )

    profit_gbp = to_decimal(profit_gbp)

    parent_percentage = (
        to_decimal(INDIA_OWNERSHIP_PERCENTAGE) / Decimal("100")
    )

    nci_percentage = (
        to_decimal(INDIA_NCI_PERCENTAGE) / Decimal("100")
    )

    if parent_percentage + nci_percentage != Decimal("1"):
        raise ValueError(
            "Parent ownership and NCI percentages must total 100%."
        )

    parent_profit = profit_gbp * parent_percentage
    nci_profit = profit_gbp * nci_percentage

    return {
        "parent_profit_gbp": parent_profit,
        "nci_profit_gbp": nci_profit,
        "total_profit_gbp": profit_gbp,
    }

def get_fx_rate(
    fx_lookup,
    base_currency,
    quote_currency,
    rate_type,
):
    """Retrieve an exact FX rate. Never invent a missing rate."""

    key = (
        base_currency,
        quote_currency,
        rate_type,
    )

    rate = fx_lookup.get(key)

    if rate is None:
        raise ValueError(
            f"Missing FX rate: {base_currency}/"
            f"{quote_currency}, type={rate_type}"
        )

    if rate <= ZERO:
        raise ValueError(
            f"Invalid non-positive FX rate for {key}: {rate}"
        )

    return rate


def convert_to_gbp(
    amount,
    currency,
    rate_type,
    fx_lookup,
):
    """
    Convert a functional-currency amount into GBP.

    Supported currencies:
    GBP, USD, INR.

    The source FX convention is:
    quote_currency units per one base_currency unit.
    """

    amount = to_decimal(amount)

    if currency == PRESENTATION_CURRENCY:
        return round_currency(amount)

    if currency == "USD":

        rate = get_fx_rate(
            fx_lookup,
            "GBP",
            "USD",
            rate_type,
        )

        return round_currency(amount / rate)

    if currency == "INR":

        usd_inr_rate = get_fx_rate(
            fx_lookup,
            "USD",
            "INR",
            rate_type,
        )

        gbp_usd_rate = get_fx_rate(
            fx_lookup,
            "GBP",
            "USD",
            rate_type,
        )

        usd_amount = amount / usd_inr_rate
        gbp_amount = usd_amount / gbp_usd_rate

        return round_currency(gbp_amount)

    if currency == "SGD":

        raise ValueError(
            "MISSING_FX_RATE: No closing GBP/SGD rate "
            "is available for FY2024. "
            "The SGD balance must remain blocked "
            "until an approved rate is provided."
        )

    raise ValueError(
        f"Unsupported currency for GBP conversion: {currency}"
    )


def validate_required_rates(fx_lookup):
    """Check whether required consolidation rates are available."""

    required_rates = [
        ("GBP", "USD", "opening"),
        ("GBP", "USD", "average"),
        ("GBP", "USD", "h2_average"),
        ("GBP", "USD", "closing"),
        ("USD", "INR", "opening"),
        ("USD", "INR", "average"),
        ("USD", "INR", "h2_average"),
        ("USD", "INR", "closing"),
        ("GBP", "SGD", "closing"),
    ]

    missing = []

    for key in required_rates:

        if key not in fx_lookup:
            missing.append(key)

    return missing



def remeasure_uk_foreign_currency(uk_tb, fx_lookup):
    """Prepare a review report for UK foreign-currency monetary balances.

    Uses the normalized trial-balance schema.
    Does not modify the source trial balance or post journals.
    """

    results = []

    foreign_currency_rows = uk_tb[
        (uk_tb["entity_id"] == "UK")
        & (uk_tb["transaction_currency"].str.strip() != "GBP")
    ].copy()

    for _, row in foreign_currency_rows.iterrows():
        currency = str(row["transaction_currency"]).strip()
        account_code = str(row["account_code"]).strip()

        transaction_amount = to_decimal(row["transaction_amount"])
        existing_gbp_balance = (
            to_decimal(row["debit"]) - to_decimal(row["credit"])
        )

        result = {
            "entity_id": "UK",
            "account_code": account_code,
            "description": str(row["account_name"]),
            "currency": currency,
            "foreign_currency_amount": transaction_amount,
            "existing_gbp_balance": existing_gbp_balance,
            "closing_rate": None,
            "remeasured_gbp_balance": None,
            "fx_gain_loss": None,
            "status": "BLOCKED",
            "reason": None,
        }

        try:
            if currency == "USD":
                closing_rate = get_fx_rate(
                    fx_lookup,
                    "GBP",
                    "USD",
                    "closing",
                )

                remeasured_gbp = (
                    abs(transaction_amount) / closing_rate
                )

                signed_remeasured_gbp = (
                    remeasured_gbp
                    if transaction_amount >= ZERO
                    else -remeasured_gbp
                )

                fx_difference = (
                    signed_remeasured_gbp - existing_gbp_balance
                )

                result.update({
                    "closing_rate": closing_rate,
                    "remeasured_gbp_balance": round_currency(
                        signed_remeasured_gbp
                    ),
                    "fx_gain_loss": round_currency(fx_difference),
                    "status": "REVIEW_REQUIRED",
                    "reason": (
                        "Closing-rate remeasurement calculated; "
                        "review intercompany reconciliation and approval."
                    ),
                })

            elif currency == "SGD":
                raise ValueError(
                    "MISSING_FX_RATE: No closing GBP/SGD rate "
                    "is available for FY2024."
                )

            else:
                raise ValueError(
                    f"Unsupported foreign currency: {currency}"
                )

        except ValueError as exc:
            result["status"] = "BLOCKED"
            result["reason"] = str(exc)

        results.append(result)

    return pd.DataFrame(results)


if __name__ == "__main__":

    from src.data_loader import load_all_sources

    data = load_all_sources()

    fx_lookup = build_fx_lookup(data["fx_rates"])

    print("\nFX engine initialized successfully!")

    print(f"Presentation currency: {PRESENTATION_CURRENCY}")

    print(
        f"Available FX rates: {len(fx_lookup)}"
    )

    missing_rates = validate_required_rates(fx_lookup)

    if missing_rates:

        print("\nMissing required FX rates:")

        for rate in missing_rates:
            print(rate)

    else:
        print("All required consolidation FX rates are available.")

    print("\n========== FX CONVERSION TESTS ==========")

    test_cases = [
        ("US closing balance", Decimal("100000"), "USD", "closing"),
        ("US annual income", Decimal("100000"), "USD", "average"),
        ("India closing balance", Decimal("8500000"), "INR", "closing"),
        ("India post-acquisition income", Decimal("8500000"), "INR", "h2_average"),
    ]

    for label, amount, currency, rate_type in test_cases:

        converted = convert_to_gbp(
            amount,
            currency,
            rate_type,
            fx_lookup,
        )

        print(
            f"{label}: {amount} {currency} "
            f"-> GBP {converted}"
        )

    print("\n========== MISSING RATE TEST ==========")

    try:

        convert_to_gbp(
            Decimal("40000"),
            "SGD",
            "closing",
            fx_lookup,
        )

    except ValueError as error:

        print(f"Correctly blocked: {error}")
