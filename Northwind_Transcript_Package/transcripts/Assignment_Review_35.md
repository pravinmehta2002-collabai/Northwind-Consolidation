# Assignment Project Review (34)

Source: Original ChatGPT conversation export.
Messages are arranged chronologically.
Non-text attachment references are represented as placeholders.

## USER | 2026-12-18T21:33:25+05:30

{
    "statement": "Draft consolidated balance sheet",
    "period": "FY2024",
    "presentation_currency": "GBP",
    "status": "DRAFT_NOT_FINAL",
    "assets_gbp": "35327449.44",
    "liabilities_gbp": "10439837.52",
    "equity_gbp": "2641510.00",
    "balance_difference_gbp": "22246101.92",
    "accounts": [
        {
            "account_code": "1100",
            "account_name": "Cash and cash equivalents",
            "account_type": "Asset",
            "balance_gbp": "7810225.90",
            "source_rows": [
                {
                    "account_code": "1100",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "2"
                },
                {
                    "account_code": "1200",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "2"
                },
                {
                    "account_code": "1210",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "3"
                },
                {
                    "account_code": "IN-BNK-01",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "2"
                }
            ],
            "source_row_count": 4
        },
        {
            "account_code": "1200",
            "account_name": "Trade receivables",
            "account_type": "Asset",
            "balance_gbp": "6665436.66",
            "source_rows": [
                {
                    "account_code": "1200",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "3"
                },
                {
                    "account_code": "1100",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "4"
                },
                {
                    "account_code": "IN-AR",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "3"
                },
                {
                    "account_code": "1100",
                    "entity_id": "UK",
                    "journal_id": "JE-011",
                    "source_file": "adjustments.json",
                    "source_row": "JE-011-L2"
                }
            ],
            "source_row_count": 4
        },
        {
            "account_code": "1250",
            "account_name": "Intercompany receivables",
            "account_type": "Asset",
            "balance_gbp": "510774.14",
            "source_rows": [
                {
                    "account_code": "1250",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "4"
                }
            ],
            "source_row_count": 1
        },
        {
            "account_code": "1300",
            "account_name": "Inventory",
            "account_type": "Asset",
            "balance_gbp": "3218502.18",
            "source_rows": [
                {
                    "account_code": "1300",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "5"
                },
                {
                    "account_code": "1001",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "5"
                },
                {
                    "account_code": "IN-INV",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "4"
                },
                {
                    "account_code": "1300",
                    "entity_id": "US",
                    "journal_id": "JE-004",
                    "source_file": "adjustments.json",
                    "source_row": "JE-004-L2"
                }
            ],
            "source_row_count": 4
        },
        {
            "account_code": "1400",
            "account_name": "Prepayments",
            "account_type": "Asset",
            "balance_gbp": "497942.01",
            "source_rows": [
                {
                    "account_code": "1400",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "6"
                },
                {
                    "account_code": "1103",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "6"
                },
                {
                    "account_code": "IN-PRE",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "7"
                },
                {
                    "account_code": "1400",
                    "entity_id": "US",
                    "journal_id": "JE-003",
                    "source_file": "adjustments.json",
                    "source_row": "JE-003-L2"
                },
                {
                    "account_code": "1103",
                    "entity_id": "UK",
                    "journal_id": "JE-010",
                    "source_file": "adjustments.json",
                    "source_row": "JE-010-L1"
                }
            ],
            "source_row_count": 5
        },
        {
            "account_code": "1500",
            "account_name": "Property, plant and equipment - cost",
            "account_type": "Asset",
            "balance_gbp": "13174020.23",
            "source_rows": [
                {
                    "account_code": "1500",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "7"
                },
                {
                    "account_code": "0030",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "7"
                },
                {
                    "account_code": "IN-PPE",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "5"
                }
            ],
            "source_row_count": 3
        },
        {
            "account_code": "1510",
            "account_name": "Property, plant and equipment - accumulated depreciation",
            "account_type": "Asset",
            "balance_gbp": "-4166669.11",
            "source_rows": [
                {
                    "account_code": "1510",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "8"
                },
                {
                    "account_code": "0031",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "8"
                },
                {
                    "account_code": "IN-ACD",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "6"
                },
                {
                    "account_code": "1510",
                    "entity_id": "US",
                    "journal_id": "JE-002",
                    "source_file": "adjustments.json",
                    "source_row": "JE-002-L2"
                },
                {
                    "account_code": "0031",
                    "entity_id": "UK",
                    "journal_id": "JE-008",
                    "source_file": "adjustments.json",
                    "source_row": "JE-008-L2"
                },
                {
                    "account_code": "IN-ACD",
                    "entity_id": "IN",
                    "journal_id": "JE-020",
                    "source_file": "adjustments.json",
                    "source_row": "JE-020-L2"
                }
            ],
            "source_row_count": 6
        },
        {
            "account_code": "1600",
            "account_name": "Investments in subsidiaries",
            "account_type": "Asset",
            "balance_gbp": "1013567.44",
            "source_rows": [
                {
                    "account_code": "1600",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "9"
                }
            ],
            "source_row_count": 1
        },
        {
            "account_code": "1610",
            "account_name": "Investments in subsidiaries - India",
            "account_type": "Asset",
            "balance_gbp": "6603649.98",
            "source_rows": [
                {
                    "account_code": "1610",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "10"
                }
            ],
            "source_row_count": 1
        },
        {
            "account_code": "2100",
            "account_name": "Trade payables",
            "account_type": "Liability",
            "balance_gbp": "4104779.23",
            "source_rows": [
                {
                    "account_code": "2100",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "11"
                },
                {
                    "account_code": "2100",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "9"
                },
                {
                    "account_code": "IN-AP",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "8"
                }
            ],
            "source_row_count": 3
        },
        {
            "account_code": "2150",
            "account_name": "Intercompany payables",
            "account_type": "Liability",
            "balance_gbp": "490707.72",
            "source_rows": [
                {
                    "account_code": "2150",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "10"
                }
            ],
            "source_row_count": 1
        },
        {
            "account_code": "2200",
            "account_name": "Accruals",
            "account_type": "Liability",
            "balance_gbp": "859226.34",
            "source_rows": [
                {
                    "account_code": "2200",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "12"
                },
                {
                    "account_code": "2109",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "11"
                },
                {
                    "account_code": "IN-ACR",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "9"
                },
                {
                    "account_code": "2200",
                    "entity_id": "US",
                    "journal_id": "JE-001",
                    "source_file": "adjustments.json",
                    "source_row": "JE-001-L2"
                },
                {
                    "account_code": "2200",
                    "entity_id": "US",
                    "journal_id": "JE-005",
                    "source_file": "adjustments.json",
                    "source_row": "JE-005-L2"
                },
                {
                    "account_code": "2109",
                    "entity_id": "UK",
                    "journal_id": "JE-007",
                    "source_file": "adjustments.json",
                    "source_row": "JE-007-L2"
                },
                {
                    "account_code": "2109",
                    "entity_id": "UK",
                    "journal_id": "JE-009",
                    "source_file": "adjustments.json",
                    "source_row": "JE-009-L1"
                },
                {
                    "account_code": "IN-ACR",
                    "entity_id": "IN",
                    "journal_id": "JE-012",
                    "source_file": "adjustments.json",
                    "source_row": "JE-012-L2"
                },
                {
                    "account_code": "IN-ACR",
                    "entity_id": "IN",
                    "journal_id": "JE-013",
                    "source_file": "adjustments.json",
                    "source_row": "JE-013-L2"
                },
                {
                    "account_code": "IN-ACR",
                    "entity_id": "IN",
                    "journal_id": "JE-018",
                    "source_file": "adjustments.json",
                    "source_row": "JE-018-L2"
                }
            ],
            "source_row_count": 10
        },
        {
            "account_code": "2300",
            "account_name": "Deferred income",
            "account_type": "Liability",
            "balance_gbp": "303272.15",
            "source_rows": [
                {
                    "account_code": "2300",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "13"
                }
            ],
            "source_row_count": 1
        },
        {
            "account_code": "2400",
            "account_name": "Income tax payable",
            "account_type": "Liability",
            "balance_gbp": "770007.16",
            "source_rows": [
                {
                    "account_code": "2400",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "14"
                },
                {
                    "account_code": "2202",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "13"
                },
                {
                    "account_code": "IN-TAX",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "10"
                }
            ],
            "source_row_count": 3
        },
        {
            "account_code": "2500",
            "account_name": "Borrowings",
            "account_type": "Liability",
            "balance_gbp": "3911844.93",
            "source_rows": [
                {
                    "account_code": "2500",
                    "entity_id": "US",
                    "journal_id": null,
                    "source_file": "tb_us.csv",
                    "source_row": "15"
                },
                {
                    "account_code": "IN-TL",
                    "entity_id": "IN",
                    "journal_id": null,
                    "source_file": "tb_in.csv",
                    "source_row": "11"
                }
            ],
            "source_row_count": 2
        },
        {
            "account_code": "3100",
            "account_name": "Share capital",
            "account_type": "Equity",
            "balance_gbp": "1000000.00",
            "source_rows": [
                {
                    "account_code": "3000",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "14"
                }
            ],
            "source_row_count": 1
        },
        {
            "account_code": "3200",
            "account_name": "Retained earnings",
            "account_type": "Equity",
            "balance_gbp": "1641510.00",
            "source_rows": [
                {
                    "account_code": "3200",
                    "entity_id": "UK",
                    "journal_id": null,
                    "source_file": "tb_uk.csv",
                    "source_row": "15"
                }
            ],
            "source_row_count": 1
        }
    ],
    "limitations": [
        "The draft group trial balance excludes untranslated and blocked rows.",
        "Goodwill and non-controlling interest closing balances are not fully reflected in this draft trial balance.",
        "Historical equity translation rates remain unresolved.",
        "The UK deferred income mapping issue remains blocked.",
        "The UK SGD bank balance cannot be translated without a closing exchange rate.",
        "Proposed consolidation journals have not been approved or posted.",
        "The India investment balance requires reconciliation.",
        "This draft balance sheet is not a final or balanced group statement."
    ]
}

## USER | 2026-12-18T21:35:21+05:30

Ab next report check karte hain: **changes in equity**. Isse verify hoga ki opening equity, India acquisition NCI, post-acquisition profit aur translation reserve movements sahi tarah disclose ho rahe hain ya nahi.



PowerShell mein yeh command run karke poora output bhejo:
```powershell
Get-Content output\changes_in_equity.json
{
    "statement": "Draft consolidated statement of changes in equity",
    "period": "FY2024",
    "presentation_currency": "GBP",
    "status": "DRAFT_NOT_FINAL",
    "opening_group_equity_gbp": "14267097.93",
    "movements": [
        {
            "type": "OPENING_BALANCE",
            "account_code": "3100",
            "account_name": "Share capital",
            "amount_gbp": "1250000.00",
            "status": "SOURCE_OPENING_BALANCE",
            "source_file": "prior_year_group.csv",
            "as_of": "2023-12-31"
        },
        {
            "type": "OPENING_BALANCE",
            "account_code": "3200",
            "account_name": "Retained earnings",
            "amount_gbp": "12604747.93",
            "status": "SOURCE_OPENING_BALANCE",
            "source_file": "prior_year_group.csv",
            "as_of": "2023-12-31"
        },
        {
            "type": "OPENING_BALANCE",
            "account_code": "3300",
            "account_name": "Translation reserve",
            "amount_gbp": "412350.00",
            "status": "SOURCE_OPENING_BALANCE",
            "source_file": "prior_year_group.csv",
            "as_of": "2023-12-31"
        },
        {
            "type": "OPENING_BALANCE",
            "account_code": "3400",
            "account_name": "Non-controlling interest",
            "amount_gbp": "0.00",
            "status": "SOURCE_OPENING_BALANCE",
            "source_file": "prior_year_group.csv",
            "as_of": "2023-12-31"
        },
        {
            "type": "PROPOSED_ACQUISITION_MOVEMENT",
            "account_code": "3400",
            "account_name": "Non-controlling interest",
            "amount_gbp": "1285958.29",
            "status": "REVIEW_REQUIRED_NOT_POSTED",
            "source_file": "acquisition_note.md",
            "source_reference": "CON-IND-ACQ-001-L5"
        },
        {
            "type": "POST_ACQUISITION_PROFIT",
            "account_code": "3200",
            "account_name": "Retained earnings attributable to owners",
            "amount_gbp": "243432.25",
            "status": "VALIDATION_CLEAR_NOT_FORMALLY_APPROVED",
            "source_reference": "India post-acquisition profit; 80% parent share"
        },
        {
            "type": "POST_ACQUISITION_PROFIT",
            "account_code": "3400",
            "account_name": "Non-controlling interest",
            "amount_gbp": "60858.06",
            "status": "VALIDATION_CLEAR_NOT_FORMALLY_APPROVED",
            "source_reference": "India post-acquisition profit; 20% NCI share"
        },
        {
            "type": "FOREIGN_CURRENCY_TRANSLATION",
            "account_code": "3300",
            "account_name": "Translation reserve attributable to owners",
            "amount_gbp": "-110780.13",
            "status": "VALIDATION_CLEAR_NOT_FORMALLY_APPROVED",
            "source_reference": "India parent FCTR"
        },
        {
            "type": "FOREIGN_CURRENCY_TRANSLATION",
            "account_code": "3400",
            "account_name": "NCI share of translation difference",
            "amount_gbp": "-21708.82",
            "status": "VALIDATION_CLEAR_NOT_FORMALLY_APPROVED",
            "source_reference": "India NCI FCTR"
        }
    ],
    "closing_group_equity_gbp": null,
    "closing_group_equity_reason": "Final group closing equity cannot be established until proposed journals, unresolved translation exceptions, and group profit attribution are reviewed and approved.",
    "limitations": [
        "India acquisition-date NCI is proposed and not posted.",
        "India post-acquisition profit allocation is not formally approved.",
        "India FCTR movements are not formally approved.",
        "India movements are components, not a complete group equity reconciliation.",
        "Closing group equity is therefore not reported as a final figure."
    ]
}
(.venv) PS C:\Users\admin\Documents\Northwind-Consol
```

## ASSISTANT | 2026-12-18T21:35:24+05:30

[No text content]

## ASSISTANT | 2026-12-18T21:35:24+05:30

Changes in Equity report check kar li. **Is report ki structure aur disclosed calculations internally consistent hain.** Isme important movements alag-alag identify kiye gaye hain, aur unsupported closing figure invent nahi ki gayi.

### Verification results

| Item | Reported amount | Review |
|---|---:|---|
| Opening group equity | £14,267,097.93 | <badge color="success">Reconciles</badge> |
| Acquisition-date NCI | £1,285,958.29 | Proposed, not posted |
| Parent share of India profit | £243,432.25 | Validation clear, approval pending |
| NCI share of India profit | £60,858.06 | Validation clear, approval pending |
| Parent FCTR movement | −£110,780.13 | Approval pending |
| NCI FCTR movement | −£21,708.82 | Approval pending |
| Closing group equity | `null` | Correctly withheld |

**Opening equity calculation:**

£1,250,000 + £12,604,747.93 + £412,350 + £0 = **£14,267,097.93**.

### Kya achha hai?

1. Acquisition NCI ko posted balance nahi dikhaya gaya.
2. India ka 80% parent aur 20% NCI profit allocation separately disclosed hai.
3. Parent aur NCI ke translation movements separately disclosed hain.
4. Closing group equity ko null rakha hai, kyunki complete group reconciliation abhi available nahi hai.

### Ek improvement point

Opening balances mein `source_file` diya hai, lekin exact source row reference nahi hai. Auditor traceability aur strong karne ke liye future mein source row references add kar sakte hain. Abhi iske liye code change nahi karenge.

<badge color="success">Report review passed</badge>

Iska matlab report ki structure aur disclosed figures consistent hain—not that final group equity is verified.

### Next: README verify karte hain

Assignment mein README se setup aur **ek command mein complete output generation** explain hona chahiye.

PowerShell mein yeh run karo:

```powershell
Get-Content README.md
```

Poora output bhejo. Abhi koi file edit mat karna.

## USER | 2026-12-18T21:37:34+05:30

# Northwind Group â€” FY2024 Financial Consolidation

## Project overview

This project implements a Python-based financial consolidation review workflow for Northwind Group for the year ended 31 December 2024.

The presentation currency is GBP. The group comprises:

- Northwind Inc. â€” US parent, functional currency USD.
- Northwind UK Ltd. â€” wholly owned subsidiary, functional currency GBP.
- Northwind India Pvt Ltd. â€” 80%-owned subsidiary, functional currency INR, acquired on 1 July 2024.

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

```text
Northwind-Consolidation/
â”œâ”€â”€ input_original/
â”‚   â””â”€â”€ data/                  # Original assignment source files
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ config.py              # Reporting and source configuration
â”‚   â”œâ”€â”€ data_loader.py         # Source file loading
â”‚   â”œâ”€â”€ models.py              # Data models
â”‚   â”œâ”€â”€ normalizer.py          # Trial balance normalization
â”‚   â”œâ”€â”€ account_mapping.py     # Local-to-group account mapping
â”‚   â”œâ”€â”€ journal_validator.py   # Journal validation and classification
â”‚   â”œâ”€â”€ journal_processor.py   # Validation-clear journal preparation
â”‚   â”œâ”€â”€ trial_balance.py       # Adjusted trial balance construction
â”‚   â”œâ”€â”€ fx_engine.py           # FX rates and currency translation
â”‚   â”œâ”€â”€ data_quality.py        # Data-quality checks
â”‚   â”œâ”€â”€ intercompany_reconciliation.py
â”‚   â”œâ”€â”€ acquisition_accounting.py
â”‚   â”œâ”€â”€ consolidation_engine.py
â”‚   â”œâ”€â”€ consolidation_workflow.py
â”‚   â”œâ”€â”€ audit_trail.py         # Source/output integrity manifest
â”‚   â””â”€â”€ report_generator.py    # Report generation entry point
â”œâ”€â”€ tests/                     # Automated regression tests
â”œâ”€â”€ docs/
â”‚   â””â”€â”€ VALIDATION_PLAN.md
â”œâ”€â”€ output/                    # Generated review reports
â”œâ”€â”€ transcripts/
â”œâ”€â”€ requirements.txt
â””â”€â”€ README.md
```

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
| `draft_group_trial_balance.csv` | Aggregated translated balances from successfully translated rows |
| `translated_entity_trial_balance.csv` | Entity-level translated balances and statuses |
| `translation_exceptions.csv` | Blocked mappings and historical-rate exceptions |
| `proposed_consolidation_journals.csv` | Proposed acquisition and year-end consolidation entries |
| `translation_reconciliation.csv` | Entity-level translation reconciliation |
| `india_acquisition_fctr.json` | India acquisition and foreign currency translation calculations |
| `consolidation_data_quality_issues.json` | Issues produced by the current automated workflow |
| `consolidation_review_summary.md` | Human-readable review status and limitations |
| `audit_manifest.json` | Source and output integrity metadata |

The existing `data_quality_register.json` and `data_quality_register.md` are retained separately.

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
- SHA-256 hashes of the eight generated reports.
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

## ASSISTANT | 2026-12-18T21:37:35+05:30

README ka content review kar liya. **Overall README strong hai**—setup, run command, project structure, accounting limitations aur auditability clearly explained hain.

Lekin final submission se pehle kuch important gaps correct karne honge.

## README review

<badge color="success">Good</badge> Setup instructions, Python environment, dependencies, test command aur accounting limitations.

<badge color="warning">Needs update</badge> Generated outputs ki list ab incomplete hai.

Tumhare current `output/` folder mein ye additional reports bhi hain:

- `consolidated_tb.csv`
- `balance_sheet.json`
- `profit_and_loss.json`
- `changes_in_equity.json`
- `eliminations.csv`
- `issues.json`
- `control_figures_psm.json`

README mein inka purpose aur current status explain hona chahiye.

Ek aur discrepancy: README kehta hai audit manifest eight generated reports ke hashes record karta hai. Humein actual manifest aur generator code se verify karna hoga ki ye ab bhi correct hai.

Ek aur chhoti baat: pasted text mein headings aur tree ke special characters garbled dikh rahe hain (`â€”`, `â”œ`). Ye encoding issue ho sakta hai; actual README file mein verify karenge.

### Next step: audit manifest check

PowerShell mein sirf yeh command run karo:

```powershell
Get-Content output\audit_manifest.json
```

Poora output bhejo. Isse verify karenge ki manifest mein naye reports include hain ya nahi. Abhi README ya code mein koi changes mat karna.

## ASSISTANT | 2026-12-18T21:37:37+05:30

[No text content]

## USER | 2026-12-18T21:39:51+05:30

{
    "manifest_version": "1.0",
    "generated_at_utc": "2026-12-18T12:41:00.976338+00:00",
    "reporting_year": 2024,
    "presentation_currency": "GBP",
    "workflow_status": "CONSOLIDATION_REVIEW_REQUIRED",
    "posting_status": "NO_JOURNALS_POSTED",
    "accounting_approval_claimed": false,
    "source_file_count": 15,
    "source_files": [
        {
            "file": "entities.csv",
            "size_bytes": 345,
            "sha256": "c474d8bb1cd95ce975cbb2c8dae7bea76954dd8ff204efc0f7bfbdec8f335743",
            "source_key": "entities"
        },
        {
            "file": "tb_us.csv",
            "size_bytes": 1112,
            "sha256": "e1b3ed76c35aaeb81d36644e22f0a7c4d2a80be8b29f8fbf452f1e80440e7fc6",
            "source_key": "tb_us"
        },
        {
            "file": "tb_uk.csv",
            "size_bytes": 1010,
            "sha256": "335b077fee8729f6911b88d9464b2ee756fd4a6fe902e012a9036e94a733dd9e",
            "source_key": "tb_uk"
        },
        {
            "file": "tb_in.csv",
            "size_bytes": 1104,
            "sha256": "b2c7a041efcf202c7fb8b7d80a7c0d5b56d552f8edd8c6ec8c055f64be4d4bd3",
            "source_key": "tb_in"
        },
        {
            "file": "in_pl_monthly.csv",
            "size_bytes": 3615,
            "sha256": "a41458d3e4110bb0c020c6b87255142b7f6557d34a552257f78ac0b83d69f114",
            "source_key": "india_monthly_pl"
        },
        {
            "file": "group_coa.csv",
            "size_bytes": 1742,
            "sha256": "9484fd2f378a52c6575c321b81027928fa947feb2f1ba4c783add224e29e41ed",
            "source_key": "group_coa"
        },
        {
            "file": "map_uk.csv",
            "size_bytes": 683,
            "sha256": "a51daff86d60e7592b806940c9ccfb77e677da61e3fdabc45608cbebbc8073bf",
            "source_key": "uk_mapping"
        },
        {
            "file": "map_in.csv",
            "size_bytes": 703,
            "sha256": "8f7a34717d0b9970835e98d5464aa6d3b2b7eaa1f3208dc16863b55dce44cc09",
            "source_key": "india_mapping"
        },
        {
            "file": "fx_rates.csv",
            "size_bytes": 661,
            "sha256": "6711b1c39e80abc7aa7d92db52005c737bbc4bf77855936df2984be4a30f7323",
            "source_key": "fx_rates"
        },
        {
            "file": "intercompany.csv",
            "size_bytes": 769,
            "sha256": "75da721ad652a0c90ee52cefe023ac0098c49185b6242a6debc5c42cc3e23b5a",
            "source_key": "intercompany"
        },
        {
            "file": "subledger_controls.csv",
            "size_bytes": 390,
            "sha256": "24bc88bc66e750fcc683e03a3d56cfa74765d8704bc4161c681cc9fa8613e2f9",
            "source_key": "subledger_controls"
        },
        {
            "file": "prior_year_group.csv",
            "size_bytes": 353,
            "sha256": "270478b6ab91eed0bc0be672cde548f860efaef53afd45f88453a686ef2d7be9",
            "source_key": "prior_year_group"
        },
        {
            "file": "adjustments.json",
            "size_bytes": 8851,
            "sha256": "79425ab26afef47ae65fa980530b32d4b1625d28f5fff2de25da4884753ab2a0",
            "source_key": "adjustments"
        },
        {
            "file": "acquisition_note.md",
            "size_bytes": 773,
            "sha256": "4f22f310c58a4403c99c1de91b482f568181d5277e4c476205f7a6a9f9a90b0e",
            "source_key": "acquisition_note"
        },
        {
            "file": "group_policies.md",
            "size_bytes": 1745,
            "sha256": "00888e755e03b2b275bb9b77b5e71916a26b2a23cfda4dffd1dbd47447cc05d4",
            "source_key": "accounting_policies"
        }
    ],
    "output_file_count": 11,
    "output_files": [
        {
            "file": "consolidated_tb.csv",
            "size_bytes": 15945,
            "sha256": "29a67c455ff96559dfda65c6bd291c55385ed65d165d1100107089344bd9fa62"
        },
        {
            "file": "eliminations.csv",
            "size_bytes": 5042,
            "sha256": "0cc7b875b423f6ebe20016296d2ba3cd798e66cc3afe7083ca545a98e60e5ad2"
        },
        {
            "file": "draft_group_trial_balance.csv",
            "size_bytes": 15945,
            "sha256": "29a67c455ff96559dfda65c6bd291c55385ed65d165d1100107089344bd9fa62"
        },
        {
            "file": "translated_entity_trial_balance.csv",
            "size_bytes": 18243,
            "sha256": "29a570a466e47e424430d0efbc11bba88190b786c70889239d231cb54caa1c55"
        },
        {
            "file": "translation_exceptions.csv",
            "size_bytes": 1553,
            "sha256": "1c4b12e44a9b24fff7234e446812e8a156b33032f3e12dc02cc6f4f21bd51a0f"
        },
        {
            "file": "proposed_consolidation_journals.csv",
            "size_bytes": 5042,
            "sha256": "0cc7b875b423f6ebe20016296d2ba3cd798e66cc3afe7083ca545a98e60e5ad2"
        },
        {
            "file": "translation_reconciliation.csv",
            "size_bytes": 732,
            "sha256": "7befdcb3455fb8e840810e1116aa6cfb11cedf10f9ac6bc6d7bc985a9f01d1ce"
        },
        {
            "file": "india_acquisition_fctr.json",
            "size_bytes": 7084,
            "sha256": "a1dc70bc5a17355263ca9ea8aaa64d67cff6fd9eda538177f8087f8f06bcd75e"
        },
        {
            "file": "consolidation_data_quality_issues.json",
            "size_bytes": 1995,
            "sha256": "4f42dcea6aba993d5f83b0646ad082337edd9079f01b411032c0b8b1d2f677ff"
        },
        {
            "file": "issues.json",
            "size_bytes": 8146,
            "sha256": "b16ebecaa5eac59988c89b98c84d0be8298c77afe33a3e14267fe088e6ff6985"
        },
        {
            "file": "consolidation_review_summary.md",
            "size_bytes": 1701,
            "sha256": "6b87a3d46b76337f4b09655c5984b5c2ab84489f991bf0d649999ea0489ef26a"
        }
    ],
    "record_counts": {
        "adjusted_trial_balance_rows": 98,
        "translated_trial_balance_rows": 98,
        "translation_exception_rows": 5,
        "validation_clear_journals_included": 15,
        "proposed_journals": 4,
        "proposed_journal_lines": 12,
        "data_quality_issues": 3
    }
}

## ASSISTANT | 2026-12-18T21:39:53+05:30

Manifest check mein ek important finding mili hai: **audit manifest actual generated files ke saath fully synchronized nahi hai.**

### Jo verify hua

- 15 source files ke SHA-256 hashes recorded hain.
- 11 output files recorded hain.
- Workflow status `CONSOLIDATION_REVIEW_REQUIRED` hai.
- Posting status `NO_JOURNALS_POSTED` hai.
- Accounting approval falsely claim nahi ki gayi.
- Proposed journals: 4, total 12 lines.

Ye achhe audit controls hain.

### Do discrepancies

1. Naye reports manifest mein missing hain:
   - `balance_sheet.json`
   - `profit_and_loss.json`
   - `changes_in_equity.json`
   - `control_figures_psm.json`

2. `record_counts` mein `translated_trial_balance_rows: 98` diya hai, jabki pehle verify kiya tha ki 93 rows translated hain aur 5 exceptions hain. Is count ko generator se trace karna hoga.

Ek aur concern: `consolidated_tb.csv` aur `draft_group_trial_balance.csv` ke hashes identical hain. Ye intentional duplicate output ho sakta hai, lekin source code se confirm karenge.

### Next step: generator code inspect

Abhi koi code change nahi karna. Pehle dekhte hain manifest kaise ban raha hai.

PowerShell mein yeh command run karo:

```powershell
Get-Content src\report_generator.py
```

Poora output bhejo. Main exact location identify karke bataunga ki manifest ko kaise correct karna hai—bina working consolidation calculations ko disturb kiye.

## ASSISTANT | 2026-12-18T21:39:54+05:30

[No text content]

## USER | 2026-12-18T21:42:15+05:30

"""Generate reproducible Northwind FY2024 consolidation review reports."""

import json
from decimal import Decimal
from dataclasses import asdict
from pathlib import Path
import subprocess
import sys
from src.audit_trail import write_audit_manifest
from src.config import OUTPUT_DIR
from src.consolidation_workflow import build_consolidation_review_pack
from src.data_loader import load_all_sources


def generate_reports():
    data = load_all_sources()
    # Refresh the independent Stage 2 data-quality inspection.
    project_root = Path(__file__).resolve().parent.parent

    subprocess.run(
        [sys.executable, str(project_root / "inspect_inputs.py")],
        cwd=project_root,
        check=True,
    )
    result = build_consolidation_review_pack(data)

    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)

    
    # Assignment deliverable: current issues with source references and actions.
    register_path = output_dir / "data_quality_register.json"

    with register_path.open("r", encoding="utf-8") as file:
        register = json.load(file)

    issue_details = {
        "DQ-10": {
            "affected_amount": {"value": "40000.00", "currency": "SGD"},
            "system_action": "BLOCKED",
        },
        "DQ-11": {
            "affected_amount": {"value": "629840.00", "currency": "USD"},
            "system_action": "FLAGGED",
        },
        "DQ-01": {
            "affected_amount": {"value": "180000.00", "currency": "GBP"},
            "system_action": "BLOCKED",
        },
        "DQ-02": {
            "affected_amount": {"value": "1200.00", "currency": "USD"},
            "system_action": "BLOCKED",
            "disposition": "REJECTED",
        },
        "DQ-06": {
            "affected_amount": None,
            "system_action": "BLOCKED",
        },
        "DQ-05A": {
            "affected_amount": {"value": "48000.00", "currency": "USD"},
            "system_action": "FLAGGED",
        },
        "DQ-03": {
            "affected_amount": {"value": "540000.00", "currency": "INR"},
            "system_action": "BLOCKED",
        },
        "DQ-04": {
            "affected_amount": {"value": "22000.00", "currency": "USD"},
            "system_action": "BLOCKED",
            "disposition": "REJECTED",
        },
        "DQ-05B": {
            "affected_amount": {"value": "48000.00", "currency": "USD"},
            "system_action": "FLAGGED",
        },
        "DQ-07": {
            "affected_amount": {"value": "10160.00", "currency": "USD"},
            "system_action": "FLAGGED",
        },
        "DQ-08": {
            "affected_amount": {"value": "45000.00", "currency": "GBP"},
            "system_action": "FLAGGED",
        },
        "DQ-09": {
            "affected_amount": {"value": "45000.00", "currency": "GBP"},
            "system_action": "FLAGGED",
        },
    }

    assignment_issues = []

    for issue in register["issues"]:
        details = issue_details.get(issue["id"], {
            "affected_amount": None,
            "system_action": "FLAGGED",
        })

        assignment_issues.append({
            "id": issue["id"],
            "severity": issue["severity"],
            "source_file": issue["file"],
            "source_location": issue["location"],
            "finding": issue["finding"],
            "impact": issue["impact"],
            "affected_amount": details["affected_amount"],
            "system_action": details["system_action"],
            "disposition": details.get("disposition", "NOT_REJECTED"),
            "proposed_action": issue["proposed_action"],
        })

    with (output_dir / "issues.json").open("w", encoding="utf-8") as file:
        json.dump(assignment_issues, file, indent=4)


    # Assignment deliverable: consolidated trial balance with source traceability.
    result["draft_group_trial_balance"]["consolidated_tb"].to_csv(
        output_dir / "consolidated_tb.csv",
        index=False,
    )

    # Assignment deliverable: proposed elimination entries with source references.
    result["proposed_journals"].to_csv(
        output_dir / "eliminations.csv",
        index=False,
    )

    # 1. Draft translated group trial balance.
    result["draft_group_trial_balance"]["consolidated_tb"].to_csv(
        output_dir / "draft_group_trial_balance.csv",
        index=False,
    )

    # 2. Entity-level translated trial balance.
    result["translated_trial_balance"].to_csv(
        output_dir / "translated_entity_trial_balance.csv",
        index=False,
    )

    # 3. Translation exceptions.
    result["translation_exceptions"].to_csv(
        output_dir / "translation_exceptions.csv",
        index=False,
    )

    # 4. Proposed consolidation journals.
    result["proposed_journals"].to_csv(
        output_dir / "proposed_consolidation_journals.csv",
        index=False,
    )

    # 5. Translation reconciliation.
    result["translation_reconciliation"].to_csv(
        output_dir / "translation_reconciliation.csv",
        index=False,
    )


    # 6. Draft profit and loss statement.
    group_tb = result["draft_group_trial_balance"]["consolidated_tb"]

    pl_accounts = group_tb[
        group_tb["account_type"].isin(["Revenue", "Expense"])
    ].copy()

    revenue_total = Decimal("0.00")
    expense_total = Decimal("0.00")
    pl_lines = []

    for _, row in pl_accounts.iterrows():
        debit = Decimal(str(row["debit_gbp_unrounded"]))
        credit = Decimal(str(row["credit_gbp_unrounded"]))
        net_balance = Decimal(str(row["net_balance_gbp_unrounded"]))

        if row["account_type"] == "Revenue":
            amount = credit - debit
            revenue_total += amount
        else:
            amount = debit - credit
            expense_total += amount

        pl_lines.append({
            "account_code": str(row["group_account_code"]),
            "account_name": str(row["group_account_name"]),
            "account_type": str(row["account_type"]),
            "amount_gbp": str(amount.quantize(Decimal("0.01"))),
            "source_rows": json.loads(row["source_rows"]),
            "source_row_count": int(row["source_row_count"]),
        })

    draft_profit = revenue_total - expense_total

    profit_and_loss = {
        "statement": "Draft consolidated profit and loss",
        "period": "FY2024",
        "presentation_currency": "GBP",
        "status": "DRAFT_NOT_FINAL",
        "revenue_gbp": str(revenue_total.quantize(Decimal("0.01"))),
        "expenses_gbp": str(expense_total.quantize(Decimal("0.01"))),
        "draft_profit_gbp": str(draft_profit.quantize(Decimal("0.01"))),
        "accounts": pl_lines,
        "limitations": [
            "Proposed consolidation journals are not approved or posted.",
            "Intercompany management fee elimination remains review-required.",
            "The intercompany FX residual and UK payable remeasurement remain proposed adjustments.",
            "The unmatched USD 10,160 intercompany invoice remains unresolved.",
            "This draft profit is not a final group profit figure.",
        ],
    }

    with (output_dir / "profit_and_loss.json").open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(profit_and_loss, file, indent=4)

    #. Draft consolidated balance sheet.
    bs_accounts = group_tb[
        group_tb["account_type"].isin(["Asset", "Liability", "Equity"])
    ].copy()

    asset_total = Decimal("0.00")
    liability_total = Decimal("0.00")
    equity_total = Decimal("0.00")
    bs_lines = []

    for _, row in bs_accounts.iterrows():
        debit = Decimal(str(row["debit_gbp_unrounded"]))
        credit = Decimal(str(row["credit_gbp_unrounded"]))

        if row["account_type"] == "Asset":
            amount = debit - credit
            asset_total += amount
        elif row["account_type"] == "Liability":
            amount = credit - debit
            liability_total += amount
        else:
            amount = credit - debit
            equity_total += amount

        source_rows = row["source_rows"]
        if isinstance(source_rows, str):
            source_rows = json.loads(source_rows)

        bs_lines.append({
            "account_code": str(row["group_account_code"]),
            "account_name": str(row["group_account_name"]),
            "account_type": str(row["account_type"]),
            "balance_gbp": str(amount.quantize(Decimal("0.01"))),
            "source_rows": source_rows,
            "source_row_count": int(row["source_row_count"]),
        })

    balance_difference = asset_total - liability_total - equity_total

    balance_sheet = {
        "statement": "Draft consolidated balance sheet",
        "period": "FY2024",
        "presentation_currency": "GBP",
        "status": "DRAFT_NOT_FINAL",
        "assets_gbp": str(asset_total.quantize(Decimal("0.01"))),
        "liabilities_gbp": str(liability_total.quantize(Decimal("0.01"))),
        "equity_gbp": str(equity_total.quantize(Decimal("0.01"))),
        "balance_difference_gbp": str(
            balance_difference.quantize(Decimal("0.01"))
        ),
        "accounts": bs_lines,
        "limitations": [
            "The draft group trial balance excludes untranslated and blocked rows.",
            "Goodwill and non-controlling interest closing balances are not fully reflected in this draft trial balance.",
            "Historical equity translation rates remain unresolved.",
            "The UK deferred income mapping issue remains blocked.",
            "The UK SGD bank balance cannot be translated without a closing exchange rate.",
            "Proposed consolidation journals have not been approved or posted.",
            "The India investment balance requires reconciliation.",
            "This draft balance sheet is not a final or balanced group statement.",
        ],
    }

    with (output_dir / "balance_sheet.json").open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(balance_sheet, file, indent=4)

        # 8. Draft consolidated statement of changes in equity.

    prior_equity = data["prior_year_group"]
    india_fctr = result["india_fctr"]
    acquisition = result["acquisition_elimination"]

    equity_lines = []

    # Opening group equity balances.
    opening_total = Decimal("0.00")

    for _, row in prior_equity.iterrows():
        amount = Decimal(str(row["amount_gbp"]))
        opening_total += amount

        equity_lines.append({
            "type": "OPENING_BALANCE",
            "account_code": str(row["group_account"]),
            "account_name": str(row["account_name"]),
            "amount_gbp": str(amount.quantize(Decimal("0.01"))),
            "status": "SOURCE_OPENING_BALANCE",
            "source_file": "prior_year_group.csv",
            "as_of": str(row["as_of"]),
        })

    # Proposed acquisition-date NCI recognition.
    acquisition_nci = Decimal(str(acquisition["nci_gbp"]))

    equity_lines.append({
        "type": "PROPOSED_ACQUISITION_MOVEMENT",
        "account_code": "3400",
        "account_name": "Non-controlling interest",
        "amount_gbp": str(acquisition_nci.quantize(Decimal("0.01"))),
        "status": acquisition["approval_status"],
        "source_file": "acquisition_note.md",
        "source_reference": "CON-IND-ACQ-001-L5",
    })

    # India post-acquisition profit allocation.
    india_profit = Decimal(
        str(india_fctr["adjusted_post_acquisition_profit_gbp"])
    )

    parent_profit_share = india_profit * Decimal("0.80")
    nci_profit_share = india_profit * Decimal("0.20")

    equity_lines.extend([
        {
            "type": "POST_ACQUISITION_PROFIT",
            "account_code": "3200",
            "account_name": "Retained earnings attributable to owners",
            "amount_gbp": str(
                parent_profit_share.quantize(Decimal("0.01"))
            ),
            "status": india_fctr["journal_approval_status"],
            "source_reference": "India post-acquisition profit; 80% parent share",
        },
        {
            "type": "POST_ACQUISITION_PROFIT",
            "account_code": "3400",
            "account_name": "Non-controlling interest",
            "amount_gbp": str(
                nci_profit_share.quantize(Decimal("0.01"))
            ),
            "status": india_fctr["journal_approval_status"],
            "source_reference": "India post-acquisition profit; 20% NCI share",
        },
    ])

    # India foreign currency translation reserve movements.
    parent_fctr = Decimal(str(india_fctr["parent_fctr_gbp"]))
    nci_fctr = Decimal(str(india_fctr["nci_fctr_gbp"]))

    equity_lines.extend([
        {
            "type": "FOREIGN_CURRENCY_TRANSLATION",
            "account_code": "3300",
            "account_name": "Translation reserve attributable to owners",
            "amount_gbp": str(parent_fctr.quantize(Decimal("0.01"))),
            "status": india_fctr["journal_approval_status"],
            "source_reference": "India parent FCTR",
        },
        {
            "type": "FOREIGN_CURRENCY_TRANSLATION",
            "account_code": "3400",
            "account_name": "NCI share of translation difference",
            "amount_gbp": str(nci_fctr.quantize(Decimal("0.01"))),
            "status": india_fctr["journal_approval_status"],
            "source_reference": "India NCI FCTR",
        },
    ])

    changes_in_equity = {
        "statement": "Draft consolidated statement of changes in equity",
        "period": "FY2024",
        "presentation_currency": "GBP",
        "status": "DRAFT_NOT_FINAL",
        "opening_group_equity_gbp": str(
            opening_total.quantize(Decimal("0.01"))
        ),
        "movements": equity_lines,
        "closing_group_equity_gbp": None,
        "closing_group_equity_reason": (
            "Final group closing equity cannot be established until "
            "proposed journals, unresolved translation exceptions, "
            "and group profit attribution are reviewed and approved."
        ),
        "limitations": [
            "India acquisition-date NCI is proposed and not posted.",
            "India post-acquisition profit allocation is not formally approved.",
            "India FCTR movements are not formally approved.",
            "India movements are components, not a complete group equity reconciliation.",
            "Closing group equity is therefore not reported as a final figure.",
        ],
    }

    with (output_dir / "changes_in_equity.json").open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(changes_in_equity, file, indent=4)

        # 9. Required PSM control figures.

    india_post_profit = Decimal(
        str(india_fctr["adjusted_post_acquisition_profit_gbp"])
    )

    control_figures = {
        "group_revenue": {
            "value_gbp": None,
            "draft_pre_elimination_gbp": str(
                revenue_total.quantize(Decimal("0.01"))
            ),
            "reason": (
                "Final group revenue is not established because "
                "proposed eliminations and unresolved mapping issues "
                "remain unapproved."
            ),
        },
        "group_profit": {
            "value_gbp": None,
            "draft_pre_final_adjustments_gbp": str(
                draft_profit.quantize(Decimal("0.01"))
            ),
            "reason": (
                "Draft profit excludes final approved consolidation "
                "adjustments and unresolved exceptions."
            ),
        },
        "profit_owners": {
            "value_gbp": None,
            "india_component_gbp": str(
                (india_post_profit * Decimal("0.80")).quantize(
                    Decimal("0.01")
                )
            ),
            "reason": "Final group profit attributable to owners is not established.",
        },
        "profit_nci": {
            "value_gbp": None,
            "india_component_gbp": str(
                (india_post_profit * Decimal("0.20")).quantize(
                    Decimal("0.01")
                )
            ),
            "reason": "Final group profit attributable to NCI is not established.",
        },
        "nci_closing": {
            "value_gbp": None,
            "india_component_gbp": "1325107.53",
            "reason": (
                "India-only calculated closing NCI; acquisition "
                "and related movements remain unapproved."
            ),
        },
        "goodwill_closing": {
            "value_gbp": None,
            "india_component_gbp": "1375815.08",
            "reason": (
                "India-only translated closing goodwill; not a "
                "verified final group goodwill balance."
            ),
        },
        "translation_reserve_movement": {
            "value_gbp": None,
            "india_parent_fctr_gbp": str(
                parent_fctr.quantize(Decimal("0.01"))
            ),
            "india_nci_fctr_gbp": str(
                nci_fctr.quantize(Decimal("0.01"))
            ),
            "reason": (
                "India FCTR components only; full group translation "
                "reserve movement is not established."
            ),
        },
        "total_assets": {
            "value_gbp": None,
            "draft_gbp": str(asset_total.quantize(Decimal("0.01"))),
            "reason": (
                "Draft translated balance excludes unresolved "
                "translation exceptions and unposted consolidation journals."
            ),
        },
        "total_equity": {
            "value_gbp": None,
            "draft_gbp": str(equity_total.quantize(Decimal("0.01"))),
            "reason": (
                "Draft translated equity excludes complete acquisition, "
                "NCI and translation reserve movements."
            ),
        },
        "intercompany_difference": {
            "matched_invoice_usd": str(
                result["intercompany_balance_elimination"]["matched_usd"]
            ),
            "unmatched_invoice_usd": str(
                result["intercompany_balance_elimination"]["unmatched_usd"]
            ),
            "pnl_elimination_residual_gbp": "2124.83",
            "uk_payable_remeasurement_gbp": str(
                result["intercompany_balance_elimination"][
                    "uk_remeasurement_gbp"
                ].quantize(Decimal("0.01"))
            ),
            "uk_ar_subledger_mismatch_gbp": "45000.00",
            "uk_ap_subledger_mismatch_gbp": "45000.00",
            "reason": (
                "These are separate reconciliation causes and must "
                "not be added together as one net intercompany difference."
            ),
        },
        "sgd_bank_gbp": {
            "value_gbp": None,
            "source_amount_sgd": "40000.00",
            "reason": "GBP/SGD closing rate is unavailable; translation is blocked.",
        },
        "journals": {
            "posted": 0,
            "rejected": 2,
            "held_for_review": 3,
            "validation_clear_not_formally_approved": 15,
            "proposed_consolidation_journals": int(
                result["proposed_journal_count"]
            ),
            "proposed_consolidation_journal_lines": int(
                len(result["proposed_journals"])
            ),
        },
    }

    with (output_dir / "control_figures_psm.json").open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(control_figures, file, indent=4)


    # 6. India acquisition and FCTR calculations.
    with open(
        output_dir / "india_acquisition_fctr.json",
        "w",
        encoding="utf-8",
    ) as file:
        acquisition = result["acquisition_elimination"]

        json.dump(
            {
                "acquisition_elimination": {
                    "journal_rows": acquisition["journal_rows"].to_dict(
                        orient="records"
                    ),
                    "debit_total": str(acquisition["debit_total"]),
                    "credit_total": str(acquisition["credit_total"]),
                    "goodwill_gbp": str(acquisition["goodwill_gbp"]),
                    "nci_gbp": str(acquisition["nci_gbp"]),
                    "approval_status": acquisition["approval_status"],
                },
                "india_fctr": result["india_fctr"],
            },
            file,
            indent=4,
            default=str,
        )

    # 7. Data-quality issues from the current workflow.
    with open(
        output_dir / "consolidation_data_quality_issues.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            [asdict(issue) for issue in result["data_quality_issues"]],
            file,
            indent=4,
            default=str,
        )

    # 8. Human-readable consolidation status.
    fctr = result["india_fctr"]
    group_tb = result["draft_group_trial_balance"]

    summary = [
        "# Northwind FY2024 Consolidation Review Pack",
        "",
        "Generated by `src/report_generator.py`.",
        "",
        f"- Overall status: **{result['status']}**",
        f"- Posting status: **{result['posting_status']}**",
        f"- Adjusted trial balance rows: {len(result['adjusted_trial_balance'])}",
        f"- Translated trial balance rows: {len(result['translated_trial_balance'])}",
        f"- Successfully translated rows: {group_tb['translated_row_count']}",
        f"- Translation exceptions: {group_tb['exception_row_count']}",
        f"- Validation-clear journals included in working TB: {result['validation_clear_journal_count']}",
        f"- Proposed consolidation journals: {result['proposed_journal_count']}",
        f"- Proposed journal lines: {len(result['proposed_journals'])}",
        f"- Data-quality issues: {len(result['data_quality_issues'])}",
        "",
        "## India acquisition and translation",
        "",
        f"- Closing net assets (INR): {fctr['closing_net_assets_inr']}",
        f"- Adjusted post-acquisition profit (GBP): {fctr['adjusted_post_acquisition_profit_gbp']}",
        f"- Total India translation difference (GBP): {fctr['total_india_translation_difference_gbp']}",
        f"- Parent FCTR (GBP): {fctr['parent_fctr_gbp']}",
        f"- NCI FCTR (GBP): {fctr['nci_fctr_gbp']}",
        "",
        "## Important review limitations",
        "",
        "- Proposed journals are not approved or posted.",
        "- The 15 validation-clear source journals have not received formal approval.",
        "- UK deferred income mapping of GBP 180,000 remains blocked for human review.",
        "- Historical-rate evidence for certain equity balances remains outstanding.",
        "- UK historical acquisition support is not available in the supplied inputs.",
        "- The unmatched USD 10,160 intercompany invoice requires supporting evidence.",
        "- The UK SGD bank balance cannot be remeasured without an authoritative closing rate.",
        "- The draft translated group trial balance is not a finalized or balanced consolidated trial balance.",
        "",
        "## Generated files",
        "",
        "- `draft_group_trial_balance.csv`",
        "- `translated_entity_trial_balance.csv`",
        "- `translation_exceptions.csv`",
        "- `proposed_consolidation_journals.csv`",
        "- `translation_reconciliation.csv`",
        "- `india_acquisition_fctr.json`",
        "- `consolidation_data_quality_issues.json`",
        "",
    ]

    (output_dir / "consolidation_review_summary.md").write_text(
        "\n".join(summary),
        encoding="utf-8",
    )

    audit_path = write_audit_manifest(
        result,
        [
            "consolidated_tb.csv",
            "eliminations.csv",
            "draft_group_trial_balance.csv",
            "translated_entity_trial_balance.csv",
            "translation_exceptions.csv",
            "proposed_consolidation_journals.csv",
            "translation_reconciliation.csv",
            "india_acquisition_fctr.json",
            "consolidation_data_quality_issues.json",
            "issues.json",
            "consolidation_review_summary.md",
        ],
    )

    print("Audit manifest:", audit_path.name)
    print("CONSOLIDATION REPORTS GENERATED")
    print("Output folder:", output_dir.resolve())
    print("Files generated: 8")
    print("Existing data-quality register files were not modified.")
    print("Status:", result["status"])
    print("Posting:", result["posting_status"])


if __name__ == "__main__":
    generate_reports()

## ASSISTANT | 2026-12-18T21:42:16+05:30

Code mil gaya. Ab exact root causes clear hain. Good news: **financial calculation sections ko abhi touch karne ki zaroorat nahi hai.** Manifest aur reporting metadata mein limited corrections karenge.

### Code review mein 4 issues

1. `write_audit_manifest()` ko sirf 11 filenames diye gaye hain, isliye 4 naye JSON reports ke hashes missing hain.
2. Generator ke end mein `Files generated: 8` hardcoded hai, jabki actual outputs zyada hain.
3. `Existing data-quality register files were not modified.` galat message hai, kyunki generator `inspect_inputs.py` run karke register refresh karta hai.
4. `translated_trial_balance_rows` manifest mein 98 aa raha hai, jabki summary mein successful translated rows aur exceptions separately available hain. Is count ki definition `audit_trail.py` mein check karni hogi.

Ek aur cheez: `consolidated_tb.csv` aur `draft_group_trial_balance.csv` same DataFrame se ban rahe hain. Isliye identical hashes expected hain; duplicate content hai, necessarily bug nahi.

### Next step: audit trail code inspect

PowerShell mein yeh command run karo:

```powershell
Get-Content src\audit_trail.py
```

Poora output bhejo. Uske baad main exact minimal correction dunga. Ek baar mein ek hi change karenge, phir tests aur manifest verify karenge.

## ASSISTANT | 2026-12-18T21:42:17+05:30

[No text content]

## USER | 2026-12-18T21:44:03+05:30

"""Create a source and output integrity manifest for each report run."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


from src.config import (
    INPUT_DIR,
    OUTPUT_DIR,
    REPORTING_YEAR,
    PRESENTATION_CURRENCY,
    SOURCE_FILES,
)


def calculate_sha256(file_path: Path) -> str:
    """Return the SHA-256 hash of a file."""
    digest = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def get_file_metadata(file_path: Path, base_dir: Path) -> dict:
    """Return file identity, size and integrity hash."""
    return {
        "file": str(file_path.relative_to(base_dir)),
        "size_bytes": file_path.stat().st_size,
        "sha256": calculate_sha256(file_path),
    }


def write_audit_manifest(
    result: dict,
    generated_files: list[str],
) -> Path:
    """Write a reproducibility and file-integrity manifest.

    This manifest records execution and file integrity only.
    It does not represent accounting approval or journal posting.
    """

    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)

    source_files = []

    for source_name, filename in SOURCE_FILES.items():
        source_path = Path(INPUT_DIR) / filename

        if not source_path.is_file():
            raise FileNotFoundError(
                f"Audit manifest cannot find source file: {source_path}"
            )

        metadata = get_file_metadata(source_path, Path(INPUT_DIR))
        metadata["source_key"] = source_name
        source_files.append(metadata)

    output_metadata = []

    for filename in generated_files:
        output_path = output_dir / filename

        if not output_path.is_file():
            raise FileNotFoundError(
                f"Expected generated report not found: {output_path}"
            )

        output_metadata.append(
            get_file_metadata(output_path, output_dir)
        )

    manifest = {
        "manifest_version": "1.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "reporting_year": REPORTING_YEAR,
        "presentation_currency": PRESENTATION_CURRENCY,
        "workflow_status": result["status"],
        "posting_status": result["posting_status"],
        "accounting_approval_claimed": False,
        "source_file_count": len(source_files),
        "source_files": source_files,
        "output_file_count": len(output_metadata),
        "output_files": output_metadata,
        "record_counts": {
            "adjusted_trial_balance_rows": len(
                result["adjusted_trial_balance"]
            ),
            "translated_trial_balance_rows": len(
                result["translated_trial_balance"]
            ),
            "translation_exception_rows": len(
                result["translation_exceptions"]
            ),
            "validation_clear_journals_included": result[
                "validation_clear_journal_count"
            ],
            "proposed_journals": result["proposed_journal_count"],
            "proposed_journal_lines": len(result["proposed_journals"]),
            "data_quality_issues": len(result["data_quality_issues"]),
        },
    }

    manifest_path = output_dir / "audit_manifest.json"

    with manifest_path.open("w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=4)

    return manifest_path

## ASSISTANT | 2026-12-18T21:44:05+05:30

`audit_trail.py` ka code dekhkar ek important baat confirm hui: manifest mein `translated_trial_balance_rows: 98` ka matlab **translation process mein aaye total rows** hain, successful translated rows nahi. Kyunki 5 exceptions alag count ho rahe hain, is field ka naam thoda ambiguous hai, lekin count khud necessarily wrong nahi hai.

Abhi actual fix ki zaroorat `report_generator.py` mein hai: manifest ko 4 naye JSON reports bhi include karne hain—`profit_and_loss.json`, `balance_sheet.json`, `changes_in_equity.json`, aur `control_figures_psm.json`.

Pehle sirf manifest wali jagah locate karte hain. PowerShell mein ye command run karo:

```powershell
Select-String -Path src\report_generator.py -Pattern "write_audit_manifest" -Context 0,20
```

Output bhejo. Main usi exact section mein minimal change bataunga—baaki working code ko touch nahi karenge.

## ASSISTANT | 2026-12-18T21:44:06+05:30

[No text content]

## USER | 2026-12-18T21:50:52+05:30

> src\report_generator.py:10:from src.audit_trail import write_audit_manifest
  src\report_generator.py:11:from src.config import OUTPUT_DIR
  src\report_generator.py:12:from src.consolidation_workflow import build_consolidation_review_pack
  src\report_generator.py:13:from src.data_loader import load_all_sources
  src\report_generator.py:14:
  src\report_generator.py:15:
  src\report_generator.py:16:def generate_reports():
  src\report_generator.py:17:    data = load_all_sources()
  src\report_generator.py:18:    # Refresh the independent Stage 2 data-quality inspection.
  src\report_generator.py:19:    project_root = Path(__file__).resolve().parent.parent
  src\report_generator.py:20:
  src\report_generator.py:21:    subprocess.run(
  src\report_generator.py:22:        [sys.executable, str(project_root / "inspect_inputs.py")],
  src\report_generator.py:23:        cwd=project_root,
  src\report_generator.py:24:        check=True,
  src\report_generator.py:25:    )
  src\report_generator.py:26:    result = build_consolidation_review_pack(data)
  src\report_generator.py:27:
  src\report_generator.py:28:    output_dir = Path(OUTPUT_DIR)
  src\report_generator.py:29:    output_dir.mkdir(parents=True, exist_ok=True)
  src\report_generator.py:30:
> src\report_generator.py:641:    audit_path = write_audit_manifest(
  src\report_generator.py:642:        result,
  src\report_generator.py:643:        [
  src\report_generator.py:644:            "consolidated_tb.csv",
  src\report_generator.py:645:            "eliminations.csv",
  src\report_generator.py:646:            "draft_group_trial_balance.csv",
  src\report_generator.py:647:            "translated_entity_trial_balance.csv",
  src\report_generator.py:648:            "translation_exceptions.csv",
  src\report_generator.py:649:            "proposed_consolidation_journals.csv",
  src\report_generator.py:650:            "translation_reconciliation.csv",
  src\report_generator.py:651:            "india_acquisition_fctr.json",
  src\report_generator.py:652:            "consolidation_data_quality_issues.json",
  src\report_generator.py:653:            "issues.json",
  src\report_generator.py:654:            "consolidation_review_summary.md",
  src\report_generator.py:655:        ],
  src\report_generator.py:656:    )
  src\report_generator.py:657:
  src\report_generator.py:658:    print("Audit manifest:", audit_path.name)
  src\report_generator.py:659:    print("CONSOLIDATION REPORTS GENERATED")
  src\report_generator.py:660:    print("Output folder:", output_dir.resolve())
  src\report_generator.py:661:    print("Files generated: 8")

## ASSISTANT | 2026-12-18T21:50:53+05:30

Perfect. Lines 643–655 mein 11 reports listed hain. Humein 4 required JSON reports add karne hain.

**Abhi sirf ye change karo:** `india_acquisition_fctr.json` ke just neeche ye 4 filenames insert karo:

```python
            "profit_and_loss.json",
            "balance_sheet.json",
            "changes_in_equity.json",
            "control_figures_psm.json",
```

Section ka order ab aisa hona chahiye:

```python
            "india_acquisition_fctr.json",
            "profit_and_loss.json",
            "balance_sheet.json",
            "changes_in_equity.json",
            "control_figures_psm.json",
            "consolidation_data_quality_issues.json",
```

Save karo, phir ye command run karke output bhejo:

```powershell
Get-Content src\report_generator.py | Select-Object -Skip 638 -First 25
```

Abhi report generator run mat karna; pehle change verify karenge.

## USER | 2026-12-18T21:53:54+05:30

> src\report_generator.py:10:from src.audit_trail import write_audit_manifest
  src\report_generator.py:11:from src.config import OUTPUT_DIR
  src\report_generator.py:12:from src.consolidation_workflow import build_consolidation_review_pack
  src\report_generator.py:13:from src.data_loader import load_all_sources
  src\report_generator.py:14:
  src\report_generator.py:15:
  src\report_generator.py:16:def generate_reports():
  src\report_generator.py:17:    data = load_all_sources()
  src\report_generator.py:18:    # Refresh the independent Stage 2 data-quality inspection.
  src\report_generator.py:19:    project_root = Path(__file__).resolve().parent.parent
  src\report_generator.py:20:
  src\report_generator.py:21:    subprocess.run(
  src\report_generator.py:22:        [sys.executable, str(project_root / "inspect_inputs.py")],
  src\report_generator.py:23:        cwd=project_root,
  src\report_generator.py:24:        check=True,
  src\report_generator.py:25:    )
  src\report_generator.py:26:    result = build_consolidation_review_pack(data)
  src\report_generator.py:27:
  src\report_generator.py:28:    output_dir = Path(OUTPUT_DIR)
  src\report_generator.py:29:    output_dir.mkdir(parents=True, exist_ok=True)
  src\report_generator.py:30:
> src\report_generator.py:641:    audit_path = write_audit_manifest(
  src\report_generator.py:642:        result,
  src\report_generator.py:643:        [
  src\report_generator.py:644:            "consolidated_tb.csv",
  src\report_generator.py:645:            "eliminations.csv",
  src\report_generator.py:646:            "draft_group_trial_balance.csv",
  src\report_generator.py:647:            "translated_entity_trial_balance.csv",
  src\report_generator.py:648:            "translation_exceptions.csv",
  src\report_generator.py:649:            "proposed_consolidation_journals.csv",
  src\report_generator.py:650:            "translation_reconciliation.csv",
  src\report_generator.py:651:            "india_acquisition_fctr.json",
  src\report_generator.py:652:            "consolidation_data_quality_issues.json",
  src\report_generator.py:653:            "issues.json",
  src\report_generator.py:654:            "consolidation_review_summary.md",
  src\report_generator.py:655:        ],
  src\report_generator.py:656:    )
  src\report_generator.py:657:
  src\report_generator.py:658:    print("Audit manifest:", audit_path.name)
  src\report_generator.py:659:    print("CONSOLIDATION REPORTS GENERATED")
  src\report_generator.py:660:    print("Output folder:", output_dir.resolve())
  src\report_generator.py:661:    print("Files generated: 8")


(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-Content src\report_generator.py | Select-Object -Skip 638 -First 25
    )

    audit_path = write_audit_manifest(
        result,
        [
            "consolidated_tb.csv",
            "eliminations.csv",
            "draft_group_trial_balance.csv",
            "translated_entity_trial_balance.csv",
            "translation_exceptions.csv",
            "proposed_consolidation_journals.csv",
            "translation_reconciliation.csv",
            "india_acquisition_fctr.json",
            "profit_and_loss.json",
            "balance_sheet.json",
            "changes_in_equity.json",
            "control_figures_psm.json",
            "consolidation_data_quality_issues.json",
            "issues.json",
            "consolidation_review_summary.md",
        ],
    )

    print("Audit manifest:", audit_path.name)
    print("CONSOLIDATION REPORTS GENERATED")

## ASSISTANT | 2026-12-18T21:53:55+05:30

Great—4 reports sahi jagah add ho gaye hain. Ab manifest 11 ke bajay **15 report files** verify karega, aur agar koi listed file missing hui toh `audit_trail.py` error dega. Ye useful integrity check hai.

Ab ek chhota console-message correction bhi karte hain. `Files generated: 8` ab outdated hai. Isko `Report files included in manifest: 15` se replace karo. Saath hi neeche wali line bhi check karni hai, kyunki `inspect_inputs.py` data-quality register refresh karta hai.

Pehle ye command chalao:

```powershell
Get-Content src\report_generator.py | Select-Object -Skip 656 -First 12
```

Output bhejo; phir dono console messages ek saath accurately correct karenge.

## ASSISTANT | 2026-12-18T21:53:56+05:30

[No text content]

## USER | 2026-12-18T21:54:24+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-Content src\report_generator.py | Select-Object -Skip 656 -First 12
            "issues.json",
            "consolidation_review_summary.md",
        ],
    )

    print("Audit manifest:", audit_path.name)
    print("CONSOLIDATION REPORTS GENERATED")
    print("Output folder:", output_dir.resolve())
    print("Files generated: 8")
    print("Existing data-quality register files were not modified.")
    print("Status:", result["status"])
    print("Posting:", result["posting_status"])

## ASSISTANT | 2026-12-18T21:54:25+05:30

Ab in dono lines ko replace karo:

**Old:**
```python
    print("Files generated: 8")
    print("Existing data-quality register files were not modified.")
```

**New:**
```python
    print("Report files included in manifest: 15")
    print("Data-quality register refreshed by inspect_inputs.py.")
```

Save karne ke baad generator run karo:

```powershell
python -m src.report_generator
```

Poora output bhejna. Isse verify karenge ki saare 15 files successfully manifest mein record hue hain aur koi missing-file error nahi aaya.

## USER | 2026-12-18T21:56:18+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -m src.report_generator
Inspected 12 CSV files and 20 journals; wrote 12 issue records.
Outputs: C:\Users\admin\Documents\Northwind-Consolidation\output\data_quality_register.json and C:\Users\admin\Documents\Northwind-Consolidation\output\data_quality_register.md
Audit manifest: audit_manifest.json
CONSOLIDATION REPORTS GENERATED
Output folder: C:\Users\admin\Documents\Northwind-Consolidation\output
Report files included in manifest: 15
Data-quality register refreshed by inspect_inputs.py.
Status: CONSOLIDATION_REVIEW_REQUIRED
Posting: NO_JOURNALS_POSTED

## ASSISTANT | 2026-12-18T21:56:19+05:30

<badge color="success">Generation successful</badge>

Report generator bina error ke complete hua. Is run mein:
- 15 report files manifest ke liye include hue.
- Data-quality inspection ne 12 issue records refresh kiye.
- Workflow status `CONSOLIDATION_REVIEW_REQUIRED` raha.
- Posting status `NO_JOURNALS_POSTED` raha.

Ye expected hai—generator ne reports banayi hain, accounting approval ya journal posting claim nahi kiya.

Ab manifest ka actual count aur filenames verify karte hain. Ye command run karo:

```powershell
python -c "import json; d=json.load(open('output/audit_manifest.json',encoding='utf-8')); print('Output file count:',d['output_file_count']); print('Files:'); [print(' -',x['file']) for x in d['output_files']]"
```

Expected count **15** hona chahiye. Output bhejo; uske baad check karenge ki manifest mein sabhi 15 required report files ke hashes record hue hain.

## ASSISTANT | 2026-12-18T21:56:20+05:30

[No text content]

## USER | 2026-12-18T21:58:27+05:30

Output file count: 15
Files:
 - consolidated_tb.csv
 - eliminations.csv
 - draft_group_trial_balance.csv
 - translated_entity_trial_balance.csv
 - translation_exceptions.csv
 - proposed_consolidation_journals.csv
 - translation_reconciliation.csv
 - india_acquisition_fctr.json
 - profit_and_loss.json
 - balance_sheet.json
 - changes_in_equity.json
 - control_figures_psm.json
 - consolidation_data_quality_issues.json
 - issues.json
 - consolidation_review_summary.md

## ASSISTANT | 2026-12-18T21:58:29+05:30

<badge color="success">Manifest verified: 15/15</badge>

Manifest mein chaaron naye financial reports aa gaye hain, aur existing reports bhi listed hain. Ab audit manifest output coverage ke liye complete hai.

Ek aur important check karna hai: manifest mein har file ka SHA-256 hash aur file size current output se match hona chahiye. Sirf filename listed hona integrity verify nahi karta.

Ye command run karo:

```powershell
python -c "import json,hashlib; from pathlib import Path; d=json.load(open('output/audit_manifest.json',encoding='utf-8')); bad=[]; [(bad.append((x['file'],'SIZE_MISMATCH')) if (Path('output')/x['file']).stat().st_size != x['size_bytes'] else None, bad.append((x['file'],'HASH_MISMATCH')) if hashlib.sha256((Path('output')/x['file']).read_bytes()).hexdigest() != x['sha256'] else None) for x in d['output_files']]; print('Verified:',len(d['output_files'])-len(bad),'/',len(d['output_files'])); print('Problems:',bad)"
```

Expected result: `Verified: 15 / 15` and `Problems: []`.

Output bhejo.

## ASSISTANT | 2026-12-18T21:58:30+05:30

[No text content]
