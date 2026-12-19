# Validation Report

## 1. Purpose and validation approach

This document records the validation performed on the Northwind FY2024 consolidation prototype.

The workflow uses deterministic Python calculations for financial processing. Validation combines automated tests, journal-level checks, mapping checks, independent arithmetic recalculations, output-integrity checks and manual review of unresolved accounting exceptions.

A passing software test does not, by itself, establish that the consolidated financial statements are complete or approved.

## 2. Automated test results

**Command**

```powershell
python -m pytest -v
```

**Observed result**

- Tests collected: 28
- Tests passed: 28
- Tests failed: 0
- Test run completed successfully.

The test suite covers acquisition accounting, consolidation engine logic, workflow behaviour, data-quality handling and intercompany reconciliation.

These tests provide regression evidence for the implemented logic. They do not replace independent review of accounting assumptions or source data.

## 3. Source journal validation

### 3.1 Journal balance checks

**Command**

```powershell
python verify_journal_balances.py
```

**Observed result**

- Validation-clear source journals checked: 15
- All 15 journals passed debit-versus-credit balance checks.
- Original trial balance remained unchanged.
- All journal balance checks passed.

The five journals held for review or otherwise excluded from the validation-clear set are not represented as approved or posted.

### 3.2 Journal account mapping checks

**Command**

```powershell
python verify_journal_mapping.py
```

**Observed result**

- Journal lines checked: 30
- Mapping errors: 0
- Error details: empty.

The check confirms that each of the 30 checked journal lines resolves to the expected group account mapping. This is a mapping verification, not an approval of the underlying journals.

## 4. Independent financial arithmetic checks

### 4.1 Profit and loss

The reported P&L figures were independently recalculated using Python's `Decimal` arithmetic.

| Measure | GBP |
|---|---:|
| Revenue | 30,704,204.71 |
| Expenses | 27,646,810.06 |
| Draft profit | 3,057,394.65 |
| Recalculated difference | 0.00 |

The arithmetic identity is:

`Revenue - Expenses = Draft profit`

The reported P&L arithmetic reconciles. The result remains a draft and should not be interpreted as final approved group profit because proposed consolidation adjustments and unresolved exceptions remain.

### 4.2 Balance sheet

The reported balance sheet figures were independently recalculated.

| Measure | GBP |
|---|---:|
| Assets | 35,327,449.44 |
| Liabilities | 10,439,837.52 |
| Equity | 2,641,510.00 |
| Recalculated difference | 22,246,101.92 |

The recalculated difference agrees with the difference reported by the generator.

**Important limitation:** the balance sheet does not balance. This is disclosed rather than hidden with an unsupported balancing entry. The report remains `DRAFT_NOT_FINAL`.

## 5. Output integrity and traceability

The generated audit manifest records report file sizes and SHA-256 hashes.

The output-integrity check observed:

- Manifest output files: 15
- Files verified: 15
- File size/hash problems: none.

The manifest's `data_quality_issues` count of 3 refers specifically to the workflow-generated consolidation exceptions in `consolidation_data_quality_issues.json`. The separate input-inspection register contains 12 issues; these counts represent different validation scopes.

The consolidated trial balance includes source-row references. The reviewed output contained 27 group account rows, with source-row lineage present for the reported accounts.

The elimination output contains 12 proposed journal lines across four proposed consolidation journals. These entries are marked `REVIEW_REQUIRED_NOT_POSTED`; they are not represented as posted entries.

The report generator also includes source-row information in its P&L and balance-sheet account records. P&L source-row strings are parsed as JSON; balance-sheet source rows are parsed only when the value is still a string.

## 6. Material exceptions and limitations

The prototype deliberately retains unresolved items for human review. Examples include:

- The UK deferred-income balance of GBP 180,000 is blocked because its existing mapping to revenue is inappropriate and has not been silently replaced.
- The SGD bank balance of SGD 40,000 has no supported GBP/SGD closing rate and is not estimated.
- An unmatched intercompany invoice of USD 10,160 remains unresolved.
- Intercompany balances, UK control-account differences and foreign-currency remeasurement items require review.
- Certain proposed acquisition and consolidation adjustments remain unapproved and unposted.
- The balance sheet difference of GBP 22,246,101.92 remains unresolved.

The prototype therefore produces a draft review pack, not final approved consolidated financial statements.

## 7. AI-assisted development corrections

AI assistance was used during development for code generation, debugging and implementation guidance. AI-generated suggestions were not treated as automatically correct. Errors were checked against executable behaviour, source code and generated outputs.

The following three genuine implementation mistakes were identified in the original development conversations.

### 7.1 Verified implementation mistakes

| No. | AI-assisted development mistake | Impact | Correction |
|---|---|---|---|
| 1 | `fx_engine.py` was missing the `pandas` import while returning a DataFrame. | The foreign-currency remeasurement function raised a `NameError` when it attempted to use `pd.DataFrame`. | Added the missing `import pandas as pd` statement and subsequently verified the module's execution. |
| 2 | `acquisition_accounting.py` was missing the `pandas` import while using `pd.DataFrame` in a function annotation. | Importing the acquisition accounting module raised a `NameError`. | Added the missing pandas import and subsequently verified that the module imported successfully. |
| 3 | `build_india_acquisition_elimination()` in `consolidation_engine.py` referenced an undefined variable, `eliminated_source_rows_text`. | The India acquisition elimination function could not reliably construct its source-row lineage. | Replaced the undefined reference with the existing `source_rows_by_account[account]` mapping. Subsequent output checks confirmed source-row references in the proposed elimination entries. |

The relevant original conversation records are included in the transcript package:
- `Assignment Project Review (8)`
- `Assignment Project Review (13)`
- `Assignment Project Review (29)`

### 7.2 Additional AI analysis correction

During a later review, an initial AI analysis incorrectly treated the manifest's `data_quality_issues` count of 3 as inconsistent with the 12 records in the input-inspection register.

Inspection of the report-generation logic established that these counts represented different scopes:
- 3 workflow-generated consolidation exceptions in `consolidation_data_quality_issues.json`.
- 12 input-inspection issues in the separate input-inspection register.

The distinction was documented in this report to prevent the two validation scopes from being confused.

### 7.3 Git history limitation

The three implementation corrections were made before Git version control was initialized for this project. Consequently, the repository does not contain separate historical corrective commits for those individual fixes.

The current repository begins with the initial project commit, which contains the corrected implementation. No historical corrective commit IDs are claimed or fabricated.

This means the implementation corrections are supported by the original conversation records and the final source-code and execution checks, but the assignment's requirement for separate corrective Git commit references cannot be fully demonstrated.

### 7.4 Evidence and verification

The corrections were assessed using the original development conversations, subsequent source-code inspection and the final executable validation results.

The final validation suite contains 28 passing tests. Journal balance, account mapping, output-integrity and source-row traceability checks provide additional evidence for the final implementation.

The transcript records preserve the debugging process, including the original failures and subsequent corrections.

## 8. Overall validation conclusion

The prototype has passing automated tests, passing checks for the 15 validation-clear source journals, zero errors in the 30 checked journal account mappings, reconciled P&L arithmetic and verified output-file hashes.

However, the balance sheet remains materially out of balance, and several accounting and translation exceptions remain unresolved. Proposed consolidation journals are not posted.

**Conclusion: `CONSOLIDATION_REVIEW_REQUIRED`.** The system has produced a traceable draft consolidation review pack with explicit limitations. It has not established that the financial statements are final, balanced or approved.
