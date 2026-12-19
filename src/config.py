
from pathlib import Path
from datetime import date

# ==========================================
# SOURCE FILE REGISTRY
# ==========================================

SOURCE_FILES = {
    "entities": "entities.csv",
    "tb_us": "tb_us.csv",
    "tb_uk": "tb_uk.csv",
    "tb_in": "tb_in.csv",
    "india_monthly_pl": "in_pl_monthly.csv",
    "group_coa": "group_coa.csv",
    "uk_mapping": "map_uk.csv",
    "india_mapping": "map_in.csv",
    "fx_rates": "fx_rates.csv",
    "intercompany": "intercompany.csv",
    "subledger_controls": "subledger_controls.csv",
    "prior_year_group": "prior_year_group.csv",
    "adjustments": "adjustments.json",
    "acquisition_note": "acquisition_note.md",
    "accounting_policies": "group_policies.md",
}

# ==========================================
# PROJECT DIRECTORIES
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_DIR = PROJECT_ROOT / "input_original" / "data"
OUTPUT_DIR = PROJECT_ROOT / "output"
DOCS_DIR = PROJECT_ROOT / "docs"
TRANSCRIPTS_DIR = PROJECT_ROOT / "transcripts"

# ==========================================
# REPORTING CONFIGURATION
# ==========================================

REPORTING_YEAR = 2024

REPORTING_START = date(2024, 1, 1)
REPORTING_END = date(2024, 12, 31)

PRESENTATION_CURRENCY = "GBP"

# ==========================================
# ENTITY CONFIGURATION
# ==========================================

ENTITY_IDS = ("US", "UK", "IN")

# ==========================================
# ACQUISITION CONFIGURATION
# ==========================================

INDIA_ACQUISITION_DATE = date(2024, 7, 1)

INDIA_OWNERSHIP_PERCENTAGE = 80
INDIA_NCI_PERCENTAGE = 100 - INDIA_OWNERSHIP_PERCENTAGE

# ==========================================
# FINANCIAL PRECISION
# ==========================================

CURRENCY_DECIMALS = 2

# ==========================================
# VALIDATION ISSUE STATUSES
# ==========================================

ISSUE_STATUSES = {
    "PASS",
    "WARNING",
    "BLOCKED",
    "REJECTED",
    "PENDING_REVIEW",
}

# ==========================================
# INITIALIZE DIRECTORIES
# ==========================================

def initialize_project() -> None:
    """Create required output directories."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# INPUT VALIDATION
# ==========================================

def validate_input_directory() -> None:
    """Ensure original assignment data exists."""

    if not INPUT_DIR.is_dir():
        raise FileNotFoundError(
            f"Original input directory not found: {INPUT_DIR}"
        )

    missing_files = [
        filename
        for filename in SOURCE_FILES.values()
        if not (INPUT_DIR / filename).is_file()
    ]

    if missing_files:
        raise FileNotFoundError(
            f"Missing source files: {missing_files}"
        )


# ==========================================
# MODULE EXECUTION
# ==========================================

if __name__ == "__main__":
    initialize_project()
    validate_input_directory()

    print("Northwind configuration loaded successfully!")
    print(f"Project root: {PROJECT_ROOT}")
    print(f"Input directory: {INPUT_DIR}")
    print(f"Reporting year: {REPORTING_YEAR}")
    print(f"Presentation currency: {PRESENTATION_CURRENCY}")
    print(f"Entities: {ENTITY_IDS}")
    print(f"India ownership: {INDIA_OWNERSHIP_PERCENTAGE}%")
    print(f"India NCI: {INDIA_NCI_PERCENTAGE}%")
    print("All required source files are present.")
