
import pandas as pd

from src.normalizer import normalize_trial_balances
from src.account_mapping import map_trial_balance
from src.journal_processor import prepare_journal_entries


def build_adjusted_trial_balance(data: dict) -> pd.DataFrame:
    """Combine original mapped TB with validation-clear journal rows.

    Original source data remains unchanged.
    """

    original_tb = map_trial_balance(
        normalize_trial_balances(data),
        data,
    ).copy()

    journal_rows = prepare_journal_entries(data)

    # Preserve audit metadata for original TB records.
    metadata_columns = [
        "journal_id",
        "journal_date",
        "journal_description",
        "prepared_by",
    ]

    for column in metadata_columns:
        original_tb[column] = ""

    # Combine without modifying the original DataFrame.
    adjusted_tb = pd.concat(
        [original_tb, journal_rows],
        ignore_index=True,
        sort=False,
    )

    return adjusted_tb
