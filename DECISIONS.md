# DECISIONS.md

# Northwind Group FY2024 Consolidation — Key Decisions

**Project:** Northwind Group Financial Consolidation
**Reporting period:** FY2024
**Presentation currency:** GBP
**Status:** Consolidation review required; no journals posted.

This document records the key implementation and accounting-control decisions made while building the consolidation prototype. Decisions prioritize deterministic calculations, traceability, preservation of source evidence, and human review over automatic completion of unsupported accounting treatments.

## Decision 1 — Deterministic accounting calculations instead of LLM-generated figures

**Options considered**
- Use an LLM to calculate consolidated balances, currency translation, and journal entries.
- Use deterministic Python functions for calculations, with AI assistance limited to analysis, coding support, and review.

**Decision chosen**

Use Python and decimal-based arithmetic for financial calculations, currency conversion, journal validation, acquisition accounting, and consolidation processing.

**Reason and trade-off**

Financial calculations must be reproducible and independently testable. LLM-generated numerical results could be inconsistent or difficult to reproduce. Deterministic processing requires more explicit code and validation rules, but provides stronger control over financial outputs.

**AI suggestion and adoption status**

AI-assisted development and review were used to identify calculation approaches and potential edge cases. The deterministic implementation was retained. No LLM-generated financial figure is treated as an authoritative accounting result.

**Status:** Adopted.

## Decision 2 — Preserve original source data and maintain source-row lineage

**Options considered**
- Modify original source files to correct data before processing.
- Preserve original files and apply transformations through separate processing stages.

**Decision chosen**

Keep original assignment files unchanged under `input_original/data`. Perform loading, normalization, mapping, adjustment, and translation through separate Python modules. Include source-file and source-row references in report outputs wherever available.

**Reason and trade-off**

Preserving original evidence allows reviewers to trace reported figures back to the supplied records. It also prevents corrections from silently changing the original evidence. The trade-off is additional metadata and processing complexity.

**AI suggestion and adoption status**

AI-assisted review reinforced the need to retain source references rather than relying only on aggregated balances. Source lineage was incorporated into the output design.

**Status:** Adopted.

## Decision 3 — Block unsupported account mappings instead of guessing

**Options considered**
- Automatically select the closest group account when a mapping appears incorrect.
- Block the affected record and request accounting review.
- Allow the record through with an undocumented assumption.

**Decision chosen**

Records with unsupported or potentially incorrect mappings are blocked from the translated consolidation output and recorded as exceptions.

For example, the UK deferred-income balance of GBP 180,000 is not automatically accepted as revenue merely because the supplied mapping points to a revenue account.

**Reason and trade-off**

Automatic remapping could materially misstate revenue, liabilities, and group balances. Blocking a record reduces completeness but avoids silently introducing an unsupported accounting treatment.

**AI suggestion and adoption status**

AI-assisted review identified the risk of treating the supplied deferred-income mapping as valid. The conservative blocking approach was retained rather than inventing a replacement mapping.

**Status:** Adopted.

## Decision 4 — Separate journal validation from journal approval and posting

**Options considered**
- Automatically post all balanced journals.
- Include validation-clear journals in the working trial balance while retaining approval controls.
- Reject every journal that is not formally approved.

**Decision chosen**

Journal validation, inclusion in the working trial balance, formal approval, and posting are treated as separate stages.

Validation-clear source journals can enter the adjusted working trial balance, but this does not mean they have been formally approved or posted. Proposed consolidation journals remain marked `REVIEW_REQUIRED_NOT_POSTED`.

**Reason and trade-off**

A journal can be mathematically balanced without being supported, authorized, or appropriate under the accounting policies. Separating these stages preserves the distinction between technical validation and accounting authorization.

**AI suggestion and adoption status**

AI-assisted review highlighted the risk of describing validation-clear journals as posted. The implementation retains separate validation and posting statuses.

**Status:** Adopted.

## Decision 5 — Do not automatically eliminate unmatched intercompany balances

**Options considered**
- Eliminate all apparent intercompany balances based on account descriptions or amounts.
- Eliminate only supported matches and retain unmatched items as exceptions.
- Force differences into a balancing adjustment.

**Decision chosen**

Only supported matched intercompany records are considered for proposed elimination. Unmatched invoices and reconciliation differences remain visible for review.

The unmatched USD 10,160 invoice is not automatically eliminated. Other differences, including the UK payable remeasurement and subledger control differences, are separately identified.

**Reason and trade-off**

Automatic elimination could conceal timing differences, missing transactions, incorrect counterparties, or cut-off errors. Retaining exceptions reduces the apparent completeness of the consolidation but preserves the evidence needed for reconciliation.

**AI suggestion and adoption status**

AI-assisted review considered the risk of treating unmatched records as confirmed intercompany transactions. The implementation uses supported matching evidence and preserves unmatched items.

**Status:** Adopted.

## Decision 6 — Report missing exchange-rate evidence as an exception

**Options considered**
- Estimate a missing exchange rate using another currency or reporting period.
- Use an undocumented assumed rate.
- Retain the affected balance as a translation exception until authoritative evidence is available.

**Decision chosen**

Do not invent or estimate missing exchange rates. The UK SGD bank balance remains an explicit exception because the required GBP/SGD closing rate is unavailable.

Where translation cannot be supported, the affected item is not silently included as a completed translated balance.

**Reason and trade-off**

An assumed rate could create an unsupported foreign-currency valuation. Blocking the item makes the review pack less complete but improves transparency and prevents false precision.

**AI suggestion and adoption status**

AI-assisted review reinforced the need to distinguish unavailable rate evidence from a successfully translated balance. The exception-based approach was retained.

**Status:** Adopted.

## Decision 7 — Produce a review pack rather than force a balanced final statement

**Options considered**
- Force the draft balance sheet to balance through a plug or unsupported adjustment.
- Omit incomplete statements entirely.
- Produce clearly labelled draft statements with explicit unresolved differences and limitations.

**Decision chosen**

Generate draft financial statements, control figures, exception reports, proposed journals, and an audit manifest. Unsupported final values are represented as null with reasons rather than estimated.

The balance sheet remains labelled `DRAFT_NOT_FINAL` and reports its actual balance difference. The prototype does not claim that the financial statements are approved or that proposed journals have been posted.

**Reason and trade-off**

A forced balancing adjustment would hide unresolved accounting issues. A transparent draft review pack provides useful information while preserving the distinction between calculated components and finalized group accounts.

**AI suggestion and adoption status**

AI-assisted review helped identify the need to disclose unresolved statement differences and distinguish draft calculations from final accounting conclusions. The transparent draft-reporting approach was retained.

**Status:** Adopted.

---

## Overall decision principle

The prototype prioritizes:

1. Deterministic and reproducible financial calculations.
2. Preservation of original source evidence.
3. Traceability from reported figures to source records.
4. Explicit blocking and escalation of unsupported items.
5. Human approval before accounting journals are posted.
6. Honest reporting of incomplete or unresolved balances.

No accounting figure is treated as final merely because the software successfully generated it.

**Document status:** Initial decision record. Historical AI suggestion wording and adoption evidence must be checked against the original unedited development transcripts before final submission.
