# Northwind Group FY2024 — Consolidation Accounting Review Memo

**Reporting date:** 31 December 2024
**Presentation currency:** GBP
**Status:** CONSOLIDATION_REVIEW_REQUIRED
**Posting status:** NO_JOURNALS_POSTED

## 1. Purpose and scope

This memo documents the principal acquisition accounting, foreign currency translation, intercompany reconciliation and consolidation review findings produced by the Northwind FY2024 workflow.

The calculations are based on the supplied assignment data and group accounting policies. Proposed entries remain subject to supporting evidence, review and approval.

This memo is not a set of finalized consolidated financial statements.

## 2. India acquisition accounting

Northwind Inc. acquired an 80% interest in Northwind India Pvt Ltd on 1 July 2024 for INR 690,000,000.

The supplied acquisition note specifies proportionate-share NCI and no fair-value adjustments.

### Acquisition-date calculation

| Item | INR |
|---|---:|
| Share capital | 250,000,000 |
| Reserves at 1 April 2024 | 410,000,000 |
| Profit to acquisition date | 18,000,000 |
| Net assets at acquisition | 678,000,000 |
| Consideration | 690,000,000 |
| Parent ownership | 80% |
| NCI ownership | 20% |
| Parent share of net assets | 542,400,000 |
| NCI share of net assets | 135,600,000 |
| Goodwill | 147,600,000 |

Goodwill is calculated using the proportionate-share method:

**Goodwill = Consideration − Parent share of acquisition-date net assets.**

### GBP acquisition-date values

| Item | GBP |
|---|---:|
| Consideration | 6,543,593.06 |
| Acquisition-date net assets | 6,429,791.44 |
| Parent share of net assets | 5,143,833.15 |
| NCI | 1,285,958.29 |
| Goodwill | 1,399,759.91 |

The proposed acquisition elimination is journal `CON-IND-ACQ-001`, dated 1 July 2024.

| Account | Debit GBP | Credit GBP |
|---|---:|---:|
| Share capital | 2,370,867.05 | — |
| Retained earnings | 4,058,924.39 | — |
| Goodwill | 1,399,759.91 | — |
| Investment in subsidiaries - India | — | 6,543,593.06 |
| Non-controlling interest | — | 1,285,958.29 |
| **Total** | **7,829,551.35** | **7,829,551.35** |

This is a proposed acquisition-date elimination, not an approved or posted journal.

## 3. India year-end goodwill and FCTR

Goodwill is maintained in the subsidiary's functional currency and retranslated using the year-end closing rate.

| Item | GBP |
|---|---:|
| Goodwill at acquisition | 1,399,759.91 |
| Goodwill at 31 December 2024 | 1,375,815.07 |
| Goodwill translation movement | (23,944.83) |

The goodwill translation movement is included in the India FCTR calculation. It must not be added a second time.

### India FCTR calculation

| Item | Amount |
|---|---:|
| Closing net assets (INR) | 710,800,000.00 |
| Closing net assets (GBP) | 6,625,537.63 |
| Acquisition-date net assets (GBP) | 6,429,791.44 |
| Adjusted post-acquisition profit (GBP) | 304,290.31 |
| Net asset translation difference (GBP) | (108,544.12) |
| Goodwill translation movement (GBP) | (23,944.83) |
| **Total India translation difference (GBP)** | **(132,488.95)** |
| Parent share of FCTR (GBP) | (110,780.13) |
| NCI share of FCTR (GBP) | (21,708.82) |

The parent and NCI allocations reconcile to the total India translation difference.

The FCTR calculation includes five validation-clear India journals. Those journals have not received formal approval. The FCTR is therefore a working calculation, not a finalized posting instruction.

A separate approved year-end FCTR journal has not been produced.

## 4. Parent investment translation difference — outstanding reconciliation

The US parent investment balance in account 1610 is USD 8,274,373.43.

The draft group trial balance translates this asset at the 31 December closing rate, producing approximately GBP 6,603,649.98.

The proposed acquisition elimination credits the investment at its acquisition-date value of GBP 6,543,593.06.

The difference is approximately **GBP 60,056.92**.

This difference requires a complete consolidation and foreign currency translation reconciliation. It must not be posted automatically to the translation reserve or added to the India FCTR without establishing the correct accounting treatment and avoiding double counting.

The draft group trial balance currently retains the translated investment balance. Accordingly, the investment elimination and year-end translation reconciliation are not complete.

## 5. Intercompany reconciliation

The supplied intercompany register contains four matched US-UK management fee references and one unmatched US invoice.

| Item | Amount |
|---|---:|
| US intercompany register | USD 640,000 |
| UK intercompany register | USD 629,840 |
| Unmatched invoice | USD 10,160 |

Invoice `INV-US-2291`, dated 31 December 2024, has no corresponding UK record.

The US-side record alone does not establish that the service was received by the UK entity before year-end. The proposed accrual must remain on hold until service receipt, contractual and cut-off evidence is obtained.

### Proposed year-end intercompany entries

- `CON-IC-PNL-001`: matched management fee income and expense elimination, with the residual FX amount recorded under the supplied group policy.
- `UK-FX-REMEAS-001`: proposed remeasurement of the UK USD intercompany payable.
- `CON-IC-BAL-001`: proposed elimination of the matched intercompany receivable and payable.

All three remain `REVIEW_REQUIRED_NOT_POSTED`.

The proposed UK payable remeasurement loss is GBP 11,957.88. This is distinct from the GBP 2,124.83 residual in the intercompany P&L elimination.

The unmatched USD 10,160 invoice has not been accrued or eliminated.

## 6. Other data-quality and translation exceptions

The workflow identifies the following matters requiring review:

1. UK deferred income of GBP 180,000 is blocked because the supplied local mapping points to group revenue account 4100. It must not be automatically remapped.
2. The UK SGD bank balance of SGD 40,000 cannot be remeasured because the required authoritative GBP/SGD closing rate is missing.
3. UK trade receivables have a GBP 45,000 difference against the supplied subledger control.
4. UK trade payables have a GBP 45,000 difference against the supplied subledger control.
5. Historical-rate evidence for certain equity balances remains outstanding.
6. The UK historical acquisition support required for a complete investment and goodwill elimination is absent.

The current workflow-generated data-quality issue count is three. The separate original data-quality register contains additional source-inspection findings and should be reviewed alongside it.

## 7. Journal validation and approval status

Twenty source journals were evaluated.

- 15 were classified as validation-clear and included in the working adjusted trial balance.
- Five require review or rejection.
- JE-006 is rejected for an imbalance and also blocked due to untrusted memo content.
- JE-016 is blocked because its account is unmapped.
- JE-017 is rejected because its date falls outside FY2024.
- JE-014 and JE-019 are duplicate candidates requiring review.

Validation-clear does not mean formally approved. None of the proposed consolidation journals has been posted.

## 8. Consolidation status and outstanding work

The current workflow produces a draft translated group trial balance using successfully translated rows and retains translation exceptions separately.

It is not a finalized balanced consolidated trial balance.

The following work remains necessary before finalization:

1. Obtain evidence and resolve the UK deferred-income mapping.
2. Obtain the missing SGD closing rate or authoritative valuation support.
3. Resolve the UK trade subledger differences.
4. Obtain evidence for the unmatched intercompany invoice.
5. Complete historical-rate support and the group equity roll-forward.
6. Obtain UK historical acquisition documentation and complete its elimination.
7. Reconcile the parent investment translation difference with the complete group FCTR.
8. Prepare and review the year-end India FCTR posting.
9. Recalculate the consolidated trial balance after all approved adjustments and eliminations.
10. Verify consolidated debits and credits, assets against liabilities and equity, and profit attributable to owners and NCI.

## 9. Conclusion

The workflow provides a reproducible working consolidation review pack, including source normalization, journal validation, selected acquisition accounting calculations, FX translation, intercompany reconciliation and proposed consolidation entries.

However, unresolved mapping, FX, historical equity, acquisition and intercompany matters prevent finalization.

**Overall status: CONSOLIDATION_REVIEW_REQUIRED.**

**Posting status: NO_JOURNALS_POSTED.**
