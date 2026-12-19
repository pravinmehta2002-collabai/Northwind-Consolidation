
from src.data_loader import load_all_sources

data = load_all_sources()

print("\n========== US TRIAL BALANCE ==========\n")
print(data["tb_us"].to_string(index=False))

print("\n========== UK TRIAL BALANCE ==========\n")
print(data["tb_uk"].to_string(index=False))

print("\n========== INDIA TRIAL BALANCE ==========\n")
print(data["tb_in"].to_string(index=False))

print("\n========== INDIA DR/CR VALUES ==========\n")
print(data["tb_in"]["dr_cr"].value_counts(dropna=False))

print("\n========== UK CURRENCY VALUES ==========\n")
print(data["tb_uk"]["txn_currency"].value_counts(dropna=False))
