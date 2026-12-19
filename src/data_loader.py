
import json
from pathlib import Path
from typing import Any

import pandas as pd

from src.config import INPUT_DIR, SOURCE_FILES, validate_input_directory


def load_csv(file_path: Path) -> pd.DataFrame:
    """Load a CSV file while preserving original values and account codes."""

    return pd.read_csv(
        file_path,
        dtype="string",
        keep_default_na=False,
    )


def load_json(file_path: Path) -> dict[str, Any]:
    """Load a JSON file."""

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_text(file_path: Path) -> str:
    """Load a text or Markdown file."""

    return file_path.read_text(encoding="utf-8")


def load_all_sources() -> dict[str, Any]:
    """
    Load all assignment source files.

    CSV files are loaded as DataFrames.
    JSON files are loaded as dictionaries.
    Markdown and other text files are loaded as strings.
    """

    validate_input_directory()

    loaded_data = {}

    for source_name, filename in SOURCE_FILES.items():
        file_path = INPUT_DIR / filename

        try:
            extension = file_path.suffix.lower()

            if extension == ".csv":
                loaded_data[source_name] = load_csv(file_path)

            elif extension == ".json":
                loaded_data[source_name] = load_json(file_path)

            else:
                loaded_data[source_name] = load_text(file_path)

        except Exception as error:
            raise RuntimeError(
                f"Failed to load source file '{filename}': {error}"
            ) from error

    return loaded_data


if __name__ == "__main__":
    data = load_all_sources()

    print("\nNorthwind source data loaded successfully!")
    print(f"Total source files loaded: {len(data)}")

    print("\n========== LOADED DATA SUMMARY ==========")

    for source_name, content in data.items():

        if isinstance(content, pd.DataFrame):
            print(
                f"{source_name}: "
                f"{len(content)} rows, "
                f"{len(content.columns)} columns"
            )

        elif isinstance(content, dict):
            print(
                f"{source_name}: "
                f"JSON object with {len(content)} top-level keys"
            )

        elif isinstance(content, str):
            print(
                f"{source_name}: "
                f"Text content ({len(content)} characters)"
            )

    print("\nAll source files loaded without errors.")
