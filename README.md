# Northwind Group — FY2024 Financial Consolidation

## Project overview

This project implements a Python-based financial consolidation review workflow for Northwind Group for the year ended 31 December 2024.

The presentation currency is GBP. The group comprises:

- Northwind Inc. — US parent, functional currency USD.
- Northwind UK Ltd. — wholly owned subsidiary, functional currency GBP.
- Northwind India Pvt Ltd. — 80%-owned subsidiary, functional currency INR, acquired on 1 July 2024.

The workflow loads and normalizes source financial data, validates account mappings and journals, performs foreign currency translation, evaluates intercompany balances, calculates India acquisition accounting and prepares proposed consolidation journals.

**Current outcome: `CONSOLIDATION_REVIEW_REQUIRED`. No journals have been posted.**

## Technology

- Python 3.13
- pandas
- pydantic
- pytest
- Python standard library

Dependencies are specified in `requirements.txt`.

## Project structure

Northwind-Consolidation/
├── input_original/
│   └── data/                  # Original assignment source files
├── src/                       # Python consolidation modules
│   ├── consolidation_workflow.py
│   ├── consolidation_engine.py
│   ├── report_generator.py
│   └── ...                    # Supporting modules
├── tests/                     # Automated regression tests
├── docs/
│   ├── CONSOLIDATION_ACCOUNTING_MEMO.md
│   └── VALIDATION_PLAN.md
├── output/                    # Generated financial and audit reports
├── Northwind_Transcript_Package/
│   ├── transcripts/             # 37 Markdown transcripts + 3 original PDFs
│   ├── AI_ERROR_EVIDENCE_REVIEW.md
│   └── transcripts/README.md
├── Northwind_Transcript_Package.zip  # Complete transcript archive    # Complete transcript archive
├── ARCHITECTURE.md
├── DECISIONS.md
├── VALIDATION.md
├── REFLECTION.md
├── inspect_inputs.py
├── inspect_mappings.py
├── inspect_schema.py
├── inspect_tb_details.py
├── inspect_adjusted_balances.py
├── verify_journal_balances.py
├── verify_journal_mapping.py
├── requirements.txt
├── README.md
└── .gitignore

The `.venv/`, `.pytest_cache/` and `__pycache__/` directories are local development artifacts and are excluded from version control.


## Setup

Run these commands from the project root in PowerShell.

### 1. Create a virtual environment

```powershell
py -3.13 -m venv .venv
```

### 2. Activate it

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## Run the consolidation workflow

Generate the review reports using:

```powershell
python -m src.report_generator
```

The workflow reads the configured source files from `input_original/data` and writes reports to `output`.

The report generator also creates `audit_manifest.json`, which records source and output file hashes, reporting configuration, execution status and key record counts.

Generated reports should not be manually edited. Rerun the generator after any code or source-data changes.

## Run automated tests

From the project root:

```powershell
python -m pytest -v
```

The test suite covers acquisition accounting, consolidation calculations, workflow integration, data-quality checks and intercompany reconciliation.


## Key generated outputs

| Output | Purpose |
|---|---|
| `consolidated_tb.csv` | Consolidated group trial balance with source-row lineage and GBP balances rounded to two decimal places |
| `draft_group_trial_balance.csv` | Aggregated translated balances from successfully translated rows |
| `translated_entity_trial_balance.csv` | Entity-level translated balances and translation statuses |
| `translation_exceptions.csv` | Blocked mappings and foreign currency translation exceptions |
| `eliminations.csv` | Proposed elimination entries with source rows they eliminate and approval status |
| `proposed_consolidation_journals.csv` | Proposed acquisition and year-end consolidation journals |
| `translation_reconciliation.csv` | Entity-level translation reconciliation |
| `india_acquisition_fctr.json` | India acquisition accounting and foreign currency translation calculations |
| `profit_and_loss.json` | Draft consolidated profit and loss statement with source traceability and limitations |
| `balance_sheet.json` | Draft consolidated balance sheet with balance difference and limitations |
| `changes_in_equity.json` | Group equity movements, including proposed India NCI and translation reserve components |
| `control_figures_psm.json` | Required control figures, with unsupported values explicitly reported as null |
| `consolidation_data_quality_issues.json` | Issues identified by the consolidation workflow |
| `issues.json` | Consolidated issue register with affected amounts and system actions |
| `consolidation_review_summary.md` | Human-readable review status, reconciliation information and limitations |
| `audit_manifest.json` | SHA-256 hashes, file sizes, source metadata and report-run integrity information |

The separate `data_quality_register.json` and `data_quality_register.md` files are refreshed by `inspect_inputs.py`. They are not included in the 15-file output manifest.


## Important accounting and control limitations

The generated outputs are a review pack, not approved statutory financial statements or a finalized consolidation.

The following items require further evidence, review or approval:

1. **Source journals:** 15 validation-clear journals are included in the working trial balance, but have not received formal approval.
2. **UK deferred income:** GBP 180,000 remains blocked because its supplied mapping points to a revenue account rather than a liability account.
3. **Historical equity rates:** Supporting historical-rate evidence is incomplete for certain equity balances.
4. **UK acquisition:** The supplied inputs do not include sufficient historical acquisition support to complete the UK acquisition elimination.
5. **Intercompany cut-off:** A USD 10,160 invoice has no matching UK record and requires supporting evidence.
6. **Foreign currency bank balance:** The UK SGD bank balance cannot be remeasured because the required authoritative closing rate is unavailable.
7. **Subledger differences:** UK trade receivables and payables each have a GBP 45,000 difference against supplied controls.
8. **Consolidated equity and FCTR:** India FCTR is calculated, but a complete year-end posting and group equity roll-forward have not been finalized.
9. **Consolidated trial balance:** The draft group trial balance excludes unresolved translation exceptions and proposed consolidation journals. It must not be treated as a finalized balanced consolidated trial balance.

Proposed journals are marked `REVIEW_REQUIRED_NOT_POSTED`. No approval or posting is implied by their preparation.

## Auditability

The audit manifest records:

- SHA-256 hashes and sizes of the 15 configured source files.
- SHA-256 hashes and sizes of the 15 configured output reports recorded in the audit manifest.
- Reporting year and presentation currency.
- Workflow and posting statuses.
- Key processing counts.

The manifest provides file-integrity and execution metadata. It is not a transaction-level audit log, an approval record or evidence of external audit assurance.

## Accounting approach

The workflow follows the supplied group accounting policies, including:

- GBP presentation currency.
- Closing-rate translation for assets and liabilities.
- Applicable average-rate translation for income and expenses.
- Historical-rate review for equity.
- Proportionate-share NCI and goodwill calculation for the India acquisition.
- Full intercompany elimination for matched items, subject to supporting evidence.
- Full-precision calculations with currency rounding at reporting or posting boundaries.

Unresolved items are retained as review exceptions rather than silently corrected or estimated.

## Current project status

**`CONSOLIDATION_REVIEW_REQUIRED`**

**`NO_JOURNALS_POSTED`**

The project automates source processing, validation, selected accounting calculations and preparation of review outputs. Final accounting approval and resolution of outstanding exceptions remain necessary before a complete consolidation can be issued.

## AI development transcripts

The complete AI-assisted development conversation records are provided in:

- `Northwind_Transcript_Package.zip`
- `Northwind_Transcript_Package/transcripts/`

The package contains 37 Markdown conversation transcripts, three original PDF conversation records (Reviews 38–40), and an AI implementation error evidence review.

The transcripts preserve the available exported conversation text. Non-text attachment contents are represented by references where the original export does not contain the underlying binary data.