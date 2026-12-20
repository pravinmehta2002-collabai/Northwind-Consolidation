# AI Error Evidence Review



This document records three concrete implementation mistakes encountered during AI-assisted development of the Northwind Group FY2024 consolidation prototype.



## 1. Missing pandas import in `fx_engine.py`



- **Conversation:** Assignment Project Review (8)

- **Transcript:** `Assignment_Review_9.md`

- **Observed error:** `NameError` because `pd` was undefined when the function attempted to return `pd.DataFrame(results)`.

- **Correction:** Added `import pandas as pd`.

- **Verification:** Subsequent foreign-currency remeasurement checks ran. The SGD item remained blocked because the required GBP/SGD exchange rate was unavailable.



## 2. Missing pandas import in `acquisition_accounting.py`



- **Conversation:** Assignment Project Review (13)

- **Transcript:** `Assignment_Review_14.md`

- **Observed error:** Importing the module raised `NameError` because `pd.DataFrame` was referenced in a type annotation before pandas was imported.

- **Correction:** Added `import pandas as pd`.

- **Verification:** Later inspection confirmed the import was present.



## 3. Undefined source-row variable in India acquisition elimination



- **Conversation:** Assignment Project Review (29)

- **Transcript:** `Assignment_Review_30.md`

- **Observed error:** `build_india_acquisition_elimination()` referenced the undefined variable `eliminated_source_rows_text`.

- **Correction:** Replaced it with the account-specific source-row collection `source_rows_by_account[account]`.

- **Verification:** Subsequent output showed source-row references on the proposed elimination lines.



## Git history limitation



These corrections were made before Git history was initialized. Therefore, the repository does not contain separate historical corrective commit references for these three mistakes. No commit IDs have been invented or backdated. The current implementation and later validation evidence should be reviewed directly.

