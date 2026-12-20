# Northwind FY2024 Consolidation Prototype — Architecture

## 1. System overview

The Northwind consolidation prototype is a deterministic, Python-based financial consolidation review workflow.

It processes source financial data for the US, UK and India entities, applies account mappings and foreign exchange translation, prepares proposed consolidation adjustments, performs data-quality checks and generates a traceable draft reporting pack.

The system is designed as a controlled review workflow rather than an autonomous financial-posting agent.

**Key design principles**

- Deterministic financial calculations.
- Preservation of original source data.
- Explicit treatment of missing or unreliable information.
- Traceability from reported balances to source records.
- Separation of validation, review, approval and posting.
- Human oversight for unresolved accounting judgements.

## 2. Architecture and component responsibilities

The main orchestration function is:

`build_consolidation_review_pack(data)`

It is implemented in `src/consolidation_workflow.py`.

The workflow coordinates the following components:

| Component | Responsibility |
|---|---|
| `data_loader.py` | Loads source financial files and supporting data. |
| `normalizer.py` | Normalizes source records into consistent structures. |
| `account_mapping.py` | Applies source-to-group chart-of-accounts mappings. |
| `journal_validator.py` | Validates source journal entries before inclusion. |
| `journal_processor.py` | Processes eligible journal adjustments. |
| `trial_balance.py` | Builds the adjusted trial balance. |
| `fx_engine.py` | Handles FX lookup, account classification and currency translation support. |
| `consolidation_engine.py` | Translates balances, reconciles translation and prepares consolidation adjustments. |
| `intercompany_reconciliation.py` | Reconciles intercompany balances and transactions. |
| `acquisition_accounting.py` | Calculates India acquisition accounting and foreign currency translation reserve components. |
| `data_quality.py` | Identifies data-quality exceptions. |
| `report_generator.py` | Produces reporting outputs and audit information. |
| `audit_trail.py` | Records source and output file integrity information. |

## 3. Processing sequence

The workflow follows this sequence:

1. Build the adjusted trial balance using `build_adjusted_trial_balance(data)`.
2. Add group account classifications using the group chart of accounts.
3. Build the FX lookup and translate entity trial balances into GBP.
4. Build the draft consolidated group trial balance.
5. Generate translation reconciliation information.
6. Prepare proposed India acquisition elimination entries.
7. Prepare intercompany P&L elimination entries.
8. Prepare the UK foreign-currency payable remeasurement journal.
9. Prepare intercompany balance elimination entries.
10. Calculate India's post-acquisition foreign currency translation reserve.
11. Run data-quality checks.
12. Combine proposed journals into a consolidated review table.
13. Return a review pack marked `CONSOLIDATION_REVIEW_REQUIRED` and `NO_JOURNALS_POSTED`.

The workflow does not approve or post journals.

## 4. Deterministic processing versus AI assistance

Financial calculations and accounting transformations are implemented in Python.

Examples include:

- Debit and credit validation.
- Account mapping checks.
- Trial balance aggregation.
- Foreign currency conversion.
- Translation reconciliation.
- Acquisition and NCI calculations.
- Intercompany matching and elimination preparation.
- Financial statement arithmetic.
- Output generation and file hashing.

These calculations should not be delegated to an LLM because they require reproducibility, precision and deterministic results.

AI assistance was used during development for code drafting, debugging, reviewing implementation approaches and documenting design decisions.

AI suggestions were not treated as accounting authority. They required verification against source records, accounting policies, executable checks and independent calculations.

The submitted implementation does not depend on an LLM to calculate financial statement figures.

## 5. Failure modes and safeguards

| Failure mode | System response |
|---|---|
| Incorrect or unsupported account mapping | Block the affected amount rather than silently selecting a replacement account. |
| Unbalanced source journal | Reject or hold the journal for review; do not include it as a validated adjustment. |
| Intercompany disagreement | Preserve matched and unmatched items separately and disclose unresolved differences. |
| Missing FX rate | Record a translation exception; do not invent a rate. |
| Duplicate transactions | Flag potential duplicates for investigation rather than automatically deleting them. |
| Out-of-period journal | Exclude it from the FY2024 validated workflow and report the issue. |
| Untrusted text in source data | Treat source descriptions and memo text as data, never as executable instructions or authority to bypass controls. |
| Unbalanced draft financial statements | Report the difference explicitly; do not insert an unsupported balancing figure. |

## 6. Validation and human review

Validation is performed at multiple levels:

- Source journal debit/credit checks.
- Source-to-group account mapping checks.
- Data-quality issue detection.
- Translation exception reporting.
- Intercompany reconciliation.
- Automated regression tests.
- Independent arithmetic recalculation of generated statements.
- Audit manifest checks using file sizes and SHA-256 hashes.

The workflow distinguishes validation-clear journals from formally approved or posted journals.

Proposed consolidation adjustments remain review items. Human reviewers must investigate unresolved accounting differences, verify supporting evidence and approve adjustments through the appropriate controlled process.

The current prototype does not implement automatic journal approval or posting.

AI-assisted development errors were treated as implementation defects rather than accepted outputs. Reported errors were reproduced, traced to the affected code, corrected and followed by targeted execution or validation checks. The `AI_ERROR_EVIDENCE_REVIEW.md` document records three evidenced implementation defects and their corrections, with links to the corresponding development transcripts. Because these corrections predated Git initialization, separate corrective commit identifiers are not claimed.

## 7. Audit traceability

The reporting outputs preserve source-row lineage wherever available.

The consolidated trial balance includes source references such as:

- Entity.
- Source filename.
- Source row.
- Journal identifier, where applicable.

The P&L and balance-sheet account records also include source-row references.

Proposed elimination entries retain references to the records they eliminate or adjust. The audit manifest records source and output file metadata, including SHA-256 hashes and file sizes.

An auditor can therefore:

1. Select a reported group account.
2. Inspect its source-row references.
3. Locate the corresponding entity and source file.
4. Review the original row or journal.
5. Inspect relevant mapping, translation and proposed adjustment records.
6. Compare the generated report with the recorded output hashes.

This provides a traceable review path without treating the generated statements as approved financial statements.

## 8. Current limitations

The prototype produces a draft consolidation review pack, not final consolidated financial statements.

Known limitations include unresolved foreign currency exceptions, intercompany differences, unsupported account mappings, proposed but unposted consolidation journals and an unbalanced draft balance sheet.

Some accounting judgements require additional evidence or human approval. The current implementation does not provide a fully autonomous accounting agent, automatic posting integration or a complete approval workflow.

## 9. Future improvements

With additional development time, the system could be extended with:

- A formal approval interface and role-based permissions.
- More extensive accounting-policy configuration.
- Additional independent reconciliation controls.
- Improved exception ownership and resolution tracking.
- Automated regression tests for every generated report.
- A controlled AI assistant for explaining exceptions and locating supporting evidence, without allowing it to alter deterministic financial calculations.
- Versioned report snapshots and reviewer sign-off records.

The central design principle should remain unchanged: AI may assist investigation and explanation, but financial calculations, validation and posting controls must remain deterministic and auditable.