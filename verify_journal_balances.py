
from decimal import Decimal

from pandas.testing import assert_frame_equal

from src.data_loader import load_all_sources
from src.normalizer import normalize_trial_balances
from src.account_mapping import map_trial_balance
from src.journal_processor import prepare_journal_entries


data = load_all_sources()

# Capture original mapped Trial Balance.
original_tb = map_trial_balance(
    normalize_trial_balances(data),
    data,
).copy(deep=True)

# Prepare journal rows.
journals = prepare_journal_entries(data)

print("INDIVIDUAL JOURNAL BALANCE REVIEW:")

for journal_id, group in journals.groupby("journal_id"):

    debit = sum(group["debit"], Decimal("0"))
    credit = sum(group["credit"], Decimal("0"))

    status = "PASS" if debit == credit else "FAIL"

    print(
        journal_id,
        "| Debit:", debit,
        "| Credit:", credit,
        "|", status,
    )

    if debit != credit:
        raise ValueError(f"Unbalanced journal: {journal_id}")

# Confirm source Trial Balance remains unchanged.
current_tb = map_trial_balance(
    normalize_trial_balances(data),
    data,
)

assert_frame_equal(original_tb, current_tb)

print("\nORIGINAL TRIAL BALANCE: UNCHANGED")
print("TOTAL JOURNALS VERIFIED:", journals["journal_id"].nunique())
print("ALL JOURNAL BALANCE CHECKS: PASSED")
