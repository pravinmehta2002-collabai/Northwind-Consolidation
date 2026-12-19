from src.data_loader import load_all_sources
from src.journal_validator import classify_journals

data = load_all_sources()
result = classify_journals(data)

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

group_accounts = set(data["group_coa"]["account_code"])

errors = []
checked = 0

print("JOURNAL ACCOUNT MAPPING REVIEW:")

for entry in result["validation_clear"]:

    for line in entry["lines"]:

        code = line["account"]

        if entry["entity"] == "US":
            group_code = code

        elif entry["entity"] == "UK":
            group_code = uk_mapping.get(code)

        elif entry["entity"] == "IN":
            group_code = india_mapping.get(code)

        else:
            group_code = None

        checked += 1

        if group_code is None or group_code not in group_accounts:
            errors.append(
                (entry["id"], entry["entity"], code, group_code)
            )

        print(
            entry["id"],
            code,
            "->",
            group_code if group_code else "MISSING",
        )

print("\nTOTAL JOURNAL LINES:", checked)
print("MAPPING ERRORS:", len(errors))
print("ERROR DETAILS:", errors)