
from decimal import Decimal

import pandas as pd

from src.journal_validator import classify_journals
from src.normalizer import get_entity_currencies, to_decimal


def prepare_journal_entries(data: dict) -> pd.DataFrame:
    """Prepare validation-clear journals as mapped entity-level TB rows.

    This function does not approve, post, or modify original source data.
    """

    classification = classify_journals(data)
    entries = classification["validation_clear"]

    entity_currencies = get_entity_currencies(data["entities"])

    uk_mapping = dict(
        zip(
            data["uk_mapping"]["local_code"],
            data["uk_mapping"]["group_code"],
        )
    )

    india_mapping = dict(
        zip(
            data["india_mapping"]["local_code"],
            data["india_mapping"]["group_code"],
        )
    )

    group_coa = {
        row["account_code"]: row
        for _, row in data["group_coa"].iterrows()
    }

    rows = []

    for entry in entries:

        entity_id = entry["entity"]
        currency = entity_currencies[entity_id]

        journal_debits = Decimal("0")
        journal_credits = Decimal("0")

        for line_number, line in enumerate(entry["lines"], start=1):

            local_code = line["account"]

            if entity_id == "US":
                group_code = local_code

            elif entity_id == "UK":
                group_code = uk_mapping.get(local_code)

            elif entity_id == "IN":
                group_code = india_mapping.get(local_code)

            else:
                raise ValueError(
                    f"Unsupported entity: {entity_id}"
                )

            if group_code is None or group_code not in group_coa:
                raise ValueError(
                    f"Missing account mapping: "
                    f"{entry['id']} / {local_code}"
                )

            debit = to_decimal(line["debit"])
            credit = to_decimal(line["credit"])

            if debit < 0 or credit < 0:
                raise ValueError(
                    f"Negative journal amount: {entry['id']}"
                )

            if debit > 0 and credit > 0:
                raise ValueError(
                    f"Both debit and credit populated: "
                    f"{entry['id']} / {local_code}"
                )

            journal_debits += debit
            journal_credits += credit

            account = group_coa[group_code]

            rows.append({
                "entity_id": entity_id,
                "account_code": local_code,
                "account_name": account["account_name"],
                "cost_centre": "",
                "period": "FY2024",
                "functional_currency": currency,
                "transaction_currency": currency,
                "transaction_amount": None,
                "debit": debit,
                "credit": credit,
                "source_file": "adjustments.json",
                "source_row": f"{entry['id']}-L{line_number}",
                "group_account_code": group_code,
                "group_account_name": account["account_name"],
                "mapping_status": "MAPPED",
                "mapping_issue": "",
                "journal_id": entry["id"],
                "journal_date": entry["date"],
                "journal_description": entry["description"],
                "prepared_by": entry["prepared_by"],
            })

        if journal_debits != journal_credits:
            raise ValueError(
                f"Unbalanced journal detected: {entry['id']} "
                f"Debit={journal_debits}, Credit={journal_credits}"
            )

    return pd.DataFrame(rows)
