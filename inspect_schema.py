
import json
from pathlib import Path

import pandas as pd

from src.config import INPUT_DIR, SOURCE_FILES

print("\n========== CSV FILE SCHEMAS ==========\n")

for name, filename in SOURCE_FILES.items():
    file_path = INPUT_DIR / filename

    if filename.endswith(".csv"):
        try:
            df = pd.read_csv(file_path)
            print(f"\nFILE: {filename}")
            print("Columns:", list(df.columns))
            print("Rows:", len(df))
            print("Sample:")
            print(df.head(2).to_string(index=False))
        except Exception as error:
            print(f"ERROR in {filename}: {error}")

print("\n========== JSON FILE STRUCTURE ==========\n")

json_path = INPUT_DIR / "adjustments.json"

try:
    with open(json_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    print(json.dumps(data, indent=2)[:10000])

except Exception as error:
    print("JSON ERROR:", error)
