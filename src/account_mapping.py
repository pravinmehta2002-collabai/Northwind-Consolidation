
import pandas as pd

from src.data_loader import load_all_sources
from src.normalizer import normalize_trial_balances


# Known mapping exception identified during source inspection.
BLOCKED_MAPPINGS = {
    ("UK", "2310"): (
        "UK deferred income is incorrectly mapped to group revenue "
        "account 4100. Expected liability classification requires "
        "human review and approval."
    )
}


def build_mapping_lookup(data: dict) -> dict:
    """Build local-to-group account mapping dictionaries."""

    return {
        "UK": dict(
            zip(
                data["uk_mapping"]["local_code"],
                data["uk_mapping"]["group_code"],
            )
        ),
        "IN": dict(
            zip(
                data["india_mapping"]["local_code"],
                data["india_mapping"]["group_code"],
            )
        ),
    }


def map_trial_balance(
    normalized_tb: pd.DataFrame,
    data: dict,
) -> pd.DataFrame:
    """Apply approved account mappings without changing source data."""

    mapping_lookup = build_mapping_lookup(data)

    group_coa = data["group_coa"].copy()

    valid_group_codes = set(group_coa["account_code"])

    group_names = dict(
        zip(
            group_coa["account_code"],
            group_coa["account_name"],
        )
    )

    mapped_records = []

    for _, row in normalized_tb.iterrows():

        entity = row["entity_id"]
        local_code = row["account_code"]

        group_code = None
        mapping_status = "MAPPED"
        mapping_issue = None

        # US accounts already use group account codes.
        if entity == "US":
            group_code = local_code

        # UK and India use local-to-group mapping files.
        else:
            group_code = mapping_lookup[entity].get(local_code)

        # Check known exceptions before allowing a mapping.
        if (entity, local_code) in BLOCKED_MAPPINGS:
            mapping_status = "BLOCKED"
            mapping_issue = BLOCKED_MAPPINGS[
                (entity, local_code)
            ]
            group_code = None

        elif group_code is None:
            mapping_status = "UNMAPPED"
            mapping_issue = (
                f"No group account mapping found for "
                f"{entity} account {local_code}."
            )

        elif group_code not in valid_group_codes:
            mapping_status = "BLOCKED"
            mapping_issue = (
                f"Group account {group_code} does not exist "
                f"in the Group Chart of Accounts."
            )
            group_code = None

        record = row.to_dict()

        record["group_account_code"] = (
            group_code if group_code is not None else ""
        )

        record["group_account_name"] = (
            group_names.get(group_code, "")
            if group_code is not None
            else ""
        )

        record["mapping_status"] = mapping_status
        record["mapping_issue"] = mapping_issue or ""

        mapped_records.append(record)

    return pd.DataFrame(mapped_records)


if __name__ == "__main__":

    data = load_all_sources()

    normalized_tb = normalize_trial_balances(data)

    mapped_tb = map_trial_balance(normalized_tb, data)

    print("\nAccount mapping process completed!")

    print("\n========== MAPPING STATUS ==========")

    print(
        mapped_tb["mapping_status"].value_counts().to_string()
    )

    print("\n========== ENTITY SUMMARY ==========")

    for entity in ("US", "UK", "IN"):

        entity_data = mapped_tb[
            mapped_tb["entity_id"] == entity
        ]

        print(f"\nEntity: {entity}")
        print(f"Total accounts: {len(entity_data)}")
        print(
            "Mapped:",
            (entity_data["mapping_status"] == "MAPPED").sum()
        )
        print(
            "Blocked:",
            (entity_data["mapping_status"] == "BLOCKED").sum()
        )
        print(
            "Unmapped:",
            (entity_data["mapping_status"] == "UNMAPPED").sum()
        )

    print("\n========== EXCEPTIONS ==========")

    exceptions = mapped_tb[
        mapped_tb["mapping_status"] != "MAPPED"
    ]

    if exceptions.empty:
        print("No mapping exceptions found.")

    else:
        print(
            exceptions[
                [
                    "entity_id",
                    "account_code",
                    "account_name",
                    "group_account_code",
                    "mapping_status",
                    "mapping_issue",
                ]
            ].to_string(index=False)
        )

    print("\nAccount mapping verification finished.")
