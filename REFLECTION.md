# Project Reflection — Northwind FY2024 Consolidation

## 1. What I would build differently with three months instead of twelve hours

I would spend more time understanding the accounting requirements, source data and group policies before implementing the workflow.

I would build stronger validation, configurable account mappings, explicit FX rate selection, reliable intercompany matching and independent report reconciliation.

I would also develop a review interface where finance users could investigate exceptions, attach evidence, approve proposed journals and maintain an audit history. Testing would include more edge cases, property-based tests and a reproducible CI pipeline.

## 2. What would break first if the system had to scale?

Handling inconsistent source data and accounting exceptions would become the first major challenge.

More entities would introduce different account structures, currencies, transaction formats, policies and reporting calendars. Maintaining accurate mappings and intercompany matching would become harder. The current sequential Python workflow could also face performance and memory limitations with larger datasets.

A production system would need configurable entity policies, stronger data contracts, incremental processing, centralized exception management, access controls and versioned source data, exchange rates and mapping rules.

## 3. What problem did I underestimate?

I underestimated how much consolidation involves investigating data quality and accounting exceptions rather than simply adding balances and converting currencies.

A mathematically correct figure may still be unsuitable for reporting if its mapping is wrong, an FX rate is missing, a journal is unbalanced or an intercompany transaction does not match.

The deferred-income mapping, missing SGD rate, unmatched invoice and balance-sheet difference showed why the system must not invent missing information or force statements to balance.

## 4. Key learning

A reliable financial automation system must know when not to calculate or proceed.

Deterministic calculations, validation, source-level traceability and human review matter more than appearing fully autonomous. AI suggestions can accelerate development, but must be independently tested before being accepted into a financial workflow.