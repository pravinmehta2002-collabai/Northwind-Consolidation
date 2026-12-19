
from src.data_loader import load_all_sources

data = load_all_sources()

print("\n========== GROUP CHART OF ACCOUNTS ==========\n")
print(data["group_coa"].to_string(index=False))

print("\n========== UK ACCOUNT MAPPING ==========\n")
print(data["uk_mapping"].to_string(index=False))

print("\n========== INDIA ACCOUNT MAPPING ==========\n")
print(data["india_mapping"].to_string(index=False))

print("\n========== MAPPING VALIDATION ==========\n")

group_codes = set(data["group_coa"]["account_code"])

for name, mapping in [
    ("UK", data["uk_mapping"]),
    ("INDIA", data["india_mapping"]),
]:
    local_codes = set(mapping["local_code"])

    missing_targets = mapping[
        ~mapping["group_code"].isin(group_codes)
    ]

    duplicate_codes = mapping[
        mapping["local_code"].duplicated(keep=False)
    ]

    print(f"\n{name} MAPPING")
    print("Total mappings:", len(mapping))
    print("Unique local accounts:", len(local_codes))
    print("Invalid group account references:")
    print(missing_targets.to_string(index=False))

    print("Duplicate local account mappings:")
    print(duplicate_codes.to_string(index=False))

print("\nInspection completed.")
