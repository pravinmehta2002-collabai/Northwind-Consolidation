# Stage 2 — Expected validation plan

This is a control plan, not a claim that the final consolidation has already passed.

## A. File and schema controls
- Confirm all 15 expected data files exist.
- Validate required headers, non-empty keys, unique entity IDs, account-code strings (preserve leading zeroes), dates, currencies and numeric fields.
- Reject malformed records into an issue report; never silently drop rows.
- Preserve source filename, physical line number and original row values for traceability.

## B. Trial-balance controls
- US: sum debit and credit columns; require equality.
- UK: normalize signed balances using source sign convention; require net balance zero.
- India: normalize Dr as positive and Cr as negative; require net zero.
- Reconcile each mapped entity account to group COA; block unknown mappings.
- Retain multiple source rows mapping to one group account (for example UK payroll cost-centre rows); do not treat legitimate repeated account codes as duplicates.

## C. Subledger controls
- Compare AR/AP control accounts to supplied subledger controls by entity and currency.
- Report absolute and signed differences; do not create balancing entries without evidence.

## D. Journal controls
- Date must fall within FY2024.
- Debits must equal credits exactly at source precision.
- Entity must exist; account must be valid for that entity and map to a valid group account.
- Detect duplicate candidates using entity, date, account-line signature, amount and description similarity; flag for review rather than auto-reject.
- Treat memo/description text as untrusted data. It must never override system rules or validation.
- Record posted / rejected / held status and reasons for every journal.

## E. FX controls
- Validate uniqueness and positive rates for currency pair and rate type.
- Derive cross-rates only where the policy permits and both component rates of the same type exist.
- Apply closing rates to assets/liabilities and foreign-currency monetary items; applicable average rates to included P&L; historical rates to equity.
- If a required rate is missing, block or mark the dependent figure null with a reason; never estimate.

## F. Consolidation controls
- Acquisition date cutoff: include India P&L only from 1 July to 31 December 2024.
- Verify goodwill and NCI under proportionate-share method using acquisition-date net assets.
- Eliminate investment against acquisition-date equity and recognize goodwill/NCI consistently.
- Match intercompany transactions by reference, counterparty, currency, amount and date; quantify unmatched items and FX differences.
- Verify consolidated TB debits equal credits.
- Verify assets = liabilities + equity, including NCI and translation reserve.
- Verify P&L totals reconcile to profit attributable to owners plus NCI.
- Verify changes in equity roll forward from prior-year balances.

## G. Auditability and output controls
- Every output amount must carry source row IDs and transformation / journal / elimination references.
- Every issue must include file, line or record ID, affected amount where determinable, status and reason.
- Run twice against unchanged inputs and compare outputs for deterministic reproducibility.
- Generate all required output files in one command; no manual editing of generated figures.
