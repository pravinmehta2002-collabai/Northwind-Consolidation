
from decimal import Decimal, InvalidOperation

import pandas as pd

from src.data_loader import load_all_sources


def to_decimal(value) -> Decimal:
    """Safely convert a source value into Decimal."""

    if value is None or pd.isna(value) or str(value).strip() == "":
        return Decimal("0")

    try:
        return Decimal(str(value).strip())
    except InvalidOperation as error:
        raise ValueError(f"Invalid financial amount: {value}") from error


def get_entity_currencies(entities: pd.DataFrame) -> dict:
    """Get the functional currency of each entity."""

    return dict(
        zip(
            entities["entity_id"],
            entities["functional_currency"],
        )
    )


def normalize_us(tb: pd.DataFrame, currency: str) -> pd.DataFrame:
    """Normalize the US trial balance."""

    records = []

    for index, row in tb.iterrows():
        records.append({
            "entity_id": "US",
            "account_code": row["account_code"],
            "account_name": row["account_name"],
            "cost_centre": "",
            "period": "",
            "functional_currency": currency,
            "transaction_currency": currency,
            "transaction_amount": None,
            "debit": to_decimal(row["debit"]),
            "credit": to_decimal(row["credit"]),
            "source_file": "tb_us.csv",
            "source_row": index + 2,
        })

    return pd.DataFrame(records)


def normalize_uk(tb: pd.DataFrame, currency: str) -> pd.DataFrame:
    """Normalize the UK trial balance using signed balances."""

    records = []

    for index, row in tb.iterrows():
        balance = to_decimal(row["balance"])

        records.append({
            "entity_id": "UK",
            "account_code": row["nominal_code"],
            "account_name": row["description"],
            "cost_centre": row["cost_centre"],
            "period": "",
            "functional_currency": currency,
            "transaction_currency": row["txn_currency"],
            "transaction_amount": to_decimal(row["txn_amount"]),
            "debit": max(balance, Decimal("0")),
            "credit": max(-balance, Decimal("0")),
            "source_file": "tb_uk.csv",
            "source_row": index + 2,
        })

    return pd.DataFrame(records)


def normalize_india(tb: pd.DataFrame, currency: str) -> pd.DataFrame:
    """Normalize the India trial balance using Dr/Cr indicators."""

    records = []

    for index, row in tb.iterrows():
        amount = to_decimal(row["amount"])
        indicator = row["dr_cr"].strip().upper()

        if indicator == "DR":
            debit = amount
            credit = Decimal("0")

        elif indicator == "CR":
            debit = Decimal("0")
            credit = amount

        else:
            raise ValueError(
                f"Unknown Dr/Cr indicator in tb_in.csv row {index + 2}: "
                f"{row['dr_cr']}"
            )

        records.append({
            "entity_id": "IN",
            "account_code": row["ledger_code"],
            "account_name": row["ledger_name"],
            "cost_centre": "",
            "period": row["period"],
            "functional_currency": currency,
            "transaction_currency": currency,
            "transaction_amount": amount,
            "debit": debit,
            "credit": credit,
            "source_file": "tb_in.csv",
            "source_row": index + 2,
        })

    return pd.DataFrame(records)


def normalize_trial_balances(data: dict) -> pd.DataFrame:
    """Convert all entity trial balances into one common structure."""

    currencies = get_entity_currencies(data["entities"])

    us = normalize_us(data["tb_us"], currencies["US"])
    uk = normalize_uk(data["tb_uk"], currencies["UK"])
    india = normalize_india(data["tb_in"], currencies["IN"])

    normalized = pd.concat(
        [us, uk, india],
        ignore_index=True,
    )

    return normalized


if __name__ == "__main__":
    data = load_all_sources()

    normalized_tb = normalize_trial_balances(data)

    print("\nTrial balances normalized successfully!")
    print(f"Total normalized records: {len(normalized_tb)}")

    print("\n========== ENTITY SUMMARY ==========")

    for entity in ("US", "UK", "IN"):
        entity_data = normalized_tb[
            normalized_tb["entity_id"] == entity
        ]

        total_debit = sum(entity_data["debit"], Decimal("0"))
        total_credit = sum(entity_data["credit"], Decimal("0"))

        print(f"\nEntity: {entity}")
        print(f"Records: {len(entity_data)}")
        print(f"Total debit: {total_debit}")
        print(f"Total credit: {total_credit}")
        print(f"Difference: {total_debit - total_credit}")

    print("\n========== NORMALIZED DATA SAMPLE ==========")
    print(normalized_tb.head(5).to_string(index=False))
