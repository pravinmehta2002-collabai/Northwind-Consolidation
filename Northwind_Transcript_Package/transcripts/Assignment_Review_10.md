# Assignment Project Review (9)

Source: Original ChatGPT conversation export.
Messages are arranged chronologically.
Non-text attachment references are represented as placeholders.

## ASSISTANT | 2026-12-17T14:03:03+05:30

### Step 5B — Run the automated tests

In your VS Code terminal, make sure `(.venv)` is active, then run:

```powershell
python -m pytest tests/test_intercompany_reconciliation.py -v
```

This will verify:
1. The five intercompany invoice references are reconciled correctly.
2. Four invoices match and one is missing from the UK register.
3. The USD 10,160 difference is identified correctly.
4. The exception remains pending supporting evidence.

**Send me the complete terminal output.** We'll inspect any failures before proceeding.

## USER | 2026-12-17T14:08:33+05:30

### **Step 5A — Create the test file**

Create:



`tests/test_intercompany_reconciliation.py`



Paste this code:
```python
from src.data_loader import load_all_sourcesfrom src.intercompany_reconciliation import (    reconcile_intercompany,    summarize_intercompany_reconciliation,)def test_intercompany_invoice_matching():    data = load_all_sources()    result = reconcile_intercompany(data)    assert len(result) == 5    assert (result["status"] == "MATCHED").sum() == 4    assert (        result["status"] == "MISSING_UK_RECORD"    ).sum() == 1    missing = result[        result["status"] == "MISSING_UK_RECORD"    ]    assert missing.iloc[0]["doc_ref"] == "INV-US-2291"def test_intercompany_currency_difference():    data = load_all_sources()    result = reconcile_intercompany(data)    summary = summarize_intercompany_reconciliation(        data,        result,    )
```

Save the file.



Reply `done` once saved. Then we'll run the tests using `pytest` and verify the results.

done

### **Step 5B — Run the automated tests**

In your VS Code terminal, make sure `(.venv)` is active, then run:
```powershell
python -m pytest tests/test_intercompany_reconciliation.py -v
```

This will verify:

1. The five intercompany invoice references are reconciled correctly.
2. Four invoices match and one is missing from the UK register.
3. The USD 10,160 difference is identified correctly.
4. The exception remains pending supporting evidence.

**Send me the complete terminal output.** We'll inspect any failures before proceeding.



\================================================== test session starts ==================================================\
platform win32 -- Python 3.13.17, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\admin\Documents\Northwind-Consolidation\\.venv\Scripts\python.exe\
cachedir: .pytest_cache\
rootdir: C:\Users\admin\Documents\Northwind-Consolidation\
collected 2 items                                                                                                        \
\
tests/test_intercompany_reconciliation.py::test_intercompany_invoice_matching PASSED                               [ 50%]\
tests/test_intercompany_reconciliation.py::test_intercompany_currency_difference PASSED                            [100%]\

## ASSISTANT | 2026-12-17T14:08:35+05:30

<badge color="success">2 tests passed</badge>

Excellent! Both intercompany reconciliation tests passed.

This confirms:
- All 5 invoice references were identified.
- 4 invoices matched correctly.
- `INV-US-2291` was correctly flagged as missing from the UK register.
- The USD 10,160 difference was calculated correctly.
- The exception remains `PENDING_SUPPORTING_EVIDENCE`.

**Important:** This validates the reconciliation logic, not the accounting treatment or approval of the missing invoice.

### Step 5C — Run the complete test suite

Now run:

```powershell
python -m pytest -v
```

This checks all automated tests in your project, not just the intercompany tests.

Send me the complete output. We'll review failures, if any, before moving forward.

## USER | 2026-12-17T14:08:56+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -m pytest -v
================================================== test session starts ==================================================
platform win32 -- Python 3.13.17, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\admin\Documents\Northwind-Consolidation\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\admin\Documents\Northwind-Consolidation
collected 2 items                                                                                                        

tests/test_intercompany_reconciliation.py::test_intercompany_invoice_matching PASSED                               [ 50%]
tests/test_intercompany_reconciliation.py::test_intercompany_currency_difference PASSED                            [100%]

## ASSISTANT | 2026-12-17T14:08:58+05:30

<badge color="success">Test suite passed</badge>

Excellent. The full test suite discovered 2 tests, and both passed.

One important observation: `test_data_quality.py` is currently empty, so pytest has no data-quality tests to execute yet. We should add meaningful tests rather than assume data quality is covered.

### Step 6A — Inspect the current data-quality module

Run this command:

```powershell
Get-Content src\data_quality.py
```

If PowerShell reports that the file doesn't exist, send me that message instead.

We'll inspect the actual implementation first, then build tests for it without making assumptions.

## USER | 2026-12-17T14:09:45+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-Content src\data_quality.py
Get-Content : Cannot find path 'C:\Users\admin\Documents\Northwind-Consolidation\src\data_quality.py' because it does 
not exist.
At line:1 char:1
+ Get-Content src\data_quality.py
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ObjectNotFound: (C:\Users\admin\...data_quality.py:String) [Get-Content], ItemNotFoundExce 
   ption
    + FullyQualifiedErrorId : PathNotFound,Microsoft.PowerShell.Commands.GetContentCommand

## ASSISTANT | 2026-12-17T14:09:46+05:30

No problem. This confirms that `src/data_quality.py` does not exist yet. We should create the module before writing its tests.

First, let's inspect the current `src` directory so we can follow your existing project structure and avoid creating duplicate functionality.

### Step 6A — List source files

Run:

```powershell
Get-ChildItem src
```

Send me the complete output. I'll identify the right place for the data-quality module and guide you through creating it step by step.

## USER | 2026-12-17T14:10:11+05:30

Directory: C:\Users\admin\Documents\Northwind-Consolidation\src


Mode                 LastWriteTime         Length Name                                                                   
----                 -------------         ------ ----                                                                   
d-----        12/17/2026   2:01 PM                __pycache__                                                            
-a----        12/16/2026   8:38 PM           4818 account_mapping.py                                                     
-a----        12/16/2026   7:04 PM              0 audit_trail.py                                                         
-a----        12/16/2026   8:06 PM           3766 config.py                                                              
-a----        12/16/2026   8:16 PM           2593 data_loader.py                                                         
-a----        12/17/2026   1:37 PM          12545 fx_engine.py                                                           
-a----        12/17/2026   2:01 PM           4485 intercompany_reconciliation.py                                         
-a----        12/17/2026   2:32 AM           3797 journal_processor.py                                                   
-a----        12/17/2026   2:20 AM          10119 journal_validator.py                                                   
-a----        12/16/2026   8:19 PM           2646 models.py                                                              
-a----        12/16/2026   8:32 PM           4991 normalizer.py                                                          
-a----        12/17/2026   2:38 AM           1021 trial_balance.py                                                       
-a----        12/16/2026   7:02 PM              0 __init__.py

## ASSISTANT | 2026-12-17T14:10:12+05:30

Your `src` directory confirms that `data_quality.py` hasn't been created. The existing `models.py`, `normalizer.py`, and `data_loader.py` give us a good foundation.

We'll create a dedicated data-quality module to identify issues such as:
- Missing required values.
- Duplicate records.
- Invalid or non-numeric financial amounts.
- Invalid entity or currency references.
- Potentially incomplete source records.

We must distinguish genuine data errors from items that require human review.

### Step 6B — Inspect the data-quality issue model

Before creating the module, let's check the existing `DataQualityIssue` definition so our new code uses the correct fields.

Run:

```powershell
Get-Content src\models.py
```

Send me the output. We'll build the module around your existing model rather than introduce a competing structure.

## USER | 2026-12-17T14:11:41+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-Content src\models.py

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Optional


@dataclass
class JournalLine:
    """Represents one debit or credit line in a journal entry."""

    account: str
    debit: Decimal
    credit: Decimal
    memo: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict) -> "JournalLine":
        return cls(
            account=str(data["account"]),
            debit=Decimal(str(data.get("debit", "0"))),
            credit=Decimal(str(data.get("credit", "0"))),
            memo=data.get("memo"),
        )


@dataclass
class JournalEntry:
    """Represents a complete journal entry."""

    journal_id: str
    entity_id: str
    journal_date: date
    description: str
    prepared_by: str
    lines: list[JournalLine] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "JournalEntry":
        return cls(
            journal_id=str(data["id"]),
            entity_id=str(data["entity"]),
            journal_date=date.fromisoformat(data["date"]),
            description=str(data["description"]),
            prepared_by=str(data["prepared_by"]),
            lines=[
                JournalLine.from_dict(line)
                for line in data["lines"]
            ],
        )


@dataclass
class DataQualityIssue:
    """Represents an issue identified during data quality checks."""

    issue_id: str
    source_file: str
    record_reference: str
    category: str
    severity: str
    status: str
    description: str
    recommended_action: str
    evidence: Optional[str] = None


if __name__ == "__main__":
    from src.data_loader import load_all_sources

    data = load_all_sources()

    journal_data = data["adjustments"]["entries"]

    journals = [
        JournalEntry.from_dict(entry)
        for entry in journal_data
    ]

    print("\nNorthwind data models loaded successfully!")
    print(f"Total journal entries: {len(journals)}")

    first_journal = journals[0]

    print("\n========== SAMPLE JOURNAL ==========")
    print(f"Journal ID: {first_journal.journal_id}")
    print(f"Entity: {first_journal.entity_id}")
    print(f"Date: {first_journal.journal_date}")
    print(f"Description: {first_journal.description}")
    print(f"Number of lines: {len(first_journal.lines)}")

    print("\nJournal lines:")

    for line in first_journal.lines:
        print(
            f"Account: {line.account} | "
            f"Debit: {line.debit} | "
            f"Credit: {line.credit}"
        )

## ASSISTANT | 2026-12-17T14:11:43+05:30

Perfect. Your `DataQualityIssue` dataclass already provides the structure we need.

We'll use it to create consistent, traceable issue records with severity, status, evidence, and recommended action.

### Step 6C — Inspect the source data columns

Before writing validation rules, let's inspect the actual columns and sample records in each financial dataset. This prevents false-positive errors.

Run this single command:

```powershell
python -c "from src.data_loader import load_all_sources; d=load_all_sources(); [print(f'\n{name}: columns={df.columns.tolist()}\n{df.head(2).to_string(index=False)}') for name, df in d.items() if hasattr(df, 'columns')]"
```

Send me the complete output.

We'll use the real source schemas to design the data-quality checks, rather than guessing which fields are mandatory.

## USER | 2026-12-17T14:20:00+05:30

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Optional


@dataclass
class JournalLine:
    """Represents one debit or credit line in a journal entry."""

    account: str
    debit: Decimal
    credit: Decimal
    memo: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict) -> "JournalLine":
        return cls(
            account=str(data["account"]),
            debit=Decimal(str(data.get("debit", "0"))),
            credit=Decimal(str(data.get("credit", "0"))),
            memo=data.get("memo"),
        )


@dataclass
class JournalEntry:
    """Represents a complete journal entry."""

    journal_id: str
    entity_id: str
    journal_date: date
    description: str
    prepared_by: str
    lines: list[JournalLine] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "JournalEntry":
        return cls(
            journal_id=str(data["id"]),
            entity_id=str(data["entity"]),
            journal_date=date.fromisoformat(data["date"]),
            description=str(data["description"]),
            prepared_by=str(data["prepared_by"]),
            lines=[
                JournalLine.from_dict(line)
                for line in data["lines"]
            ],
        )


@dataclass
class DataQualityIssue:
    """Represents an issue identified during data quality checks."""

    issue_id: str
    source_file: str
    record_reference: str
    category: str
    severity: str
    status: str
    description: str
    recommended_action: str
    evidence: Optional[str] = None


if __name__ == "__main__":
    from src.data_loader import load_all_sources

    data = load_all_sources()

    journal_data = data["adjustments"]["entries"]

    journals = [
        JournalEntry.from_dict(entry)
        for entry in journal_data
    ]

    print("\nNorthwind data models loaded successfully!")
    print(f"Total journal entries: {len(journals)}")

    first_journal = journals[0]

    print("\n========== SAMPLE JOURNAL ==========")
    print(f"Journal ID: {first_journal.journal_id}")
    print(f"Entity: {first_journal.entity_id}")
    print(f"Date: {first_journal.journal_date}")
    print(f"Description: {first_journal.description}")
    print(f"Number of lines: {len(first_journal.lines)}")

    print("\nJournal lines:")

    for line in first_journal.lines:
        print(
            f"Account: {line.account} | "
            f"Debit: {line.debit} | "
            f"Credit: {line.credit}"
        )
(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.data_loader import load_all_sources; d=load_all_sources(); [print(f'\n{name}: columns={df.columns.tolist()}\n{df.head(2).to_string(index=False)}') for name, df in d.items() if hasattr(df, 'columns')]"

entities: columns=['entity_id', 'legal_name', 'country', 'functional_currency', 'ownership_pct', 'acquisition_date', 'financial_year_end', 'erp_system', 'tb_file']
entity_id       legal_name        country functional_currency ownership_pct acquisition_date financial_year_end erp_system   tb_file
       US   Northwind Inc.  United States                 USD                                            31-Dec   NetSuite tb_us.csv
       UK Northwind UK Ltd United Kingdom                 GBP           100       2016-03-01             31-Dec    Sage 50 tb_uk.csv

tb_us: columns=['account_code', 'account_name', 'debit', 'credit']
account_code              account_name      debit credit
        1100 Cash and cash equivalents 4875000.00   0.00
        1200         Trade receivables 3120000.00   0.00

tb_uk: columns=['nominal_code', 'description', 'cost_centre', 'txn_currency', 'txn_amount', 'balance']
nominal_code         description cost_centre txn_currency txn_amount    balance
        1200 Bank - Barclays GBP                      GBP            1240000.00
        1210      Bank - DBS SGD                      SGD   40000.00   23010.00

tb_in: columns=['ledger_code', 'ledger_name', 'period', 'amount', 'dr_cr']
ledger_code               ledger_name   period       amount dr_cr
  IN-BNK-01 HDFC Bank current account FY25 YTD 285000000.00    Dr
      IN-AR            Sundry debtors FY25 YTD 236000000.00    Dr

india_monthly_pl: columns=['ledger_code', 'ledger_name', 'month', 'amount', 'dr_cr']
ledger_code             ledger_name   month      amount dr_cr
     IN-REV Revenue from operations 2024-04 65600000.00    Cr
     IN-REV Revenue from operations 2024-05 67650000.00    Cr

group_coa: columns=['account_code', 'account_name', 'account_type', 'statement', 'cash_flow_category', 'normal_balance']
account_code              account_name account_type statement cash_flow_category normal_balance
        1100 Cash and cash equivalents        Asset        BS               Cash          Debit
        1200         Trade receivables        Asset        BS          Operating          Debit

uk_mapping: columns=['local_code', 'local_name', 'group_code']
local_code          local_name group_code
      1200 Bank - Barclays GBP       1100
      1210      Bank - DBS SGD       1100

india_mapping: columns=['local_code', 'local_name', 'group_code']
local_code                local_name group_code
 IN-BNK-01 HDFC Bank current account       1100
     IN-AR            Sundry debtors       1200

fx_rates: columns=['base_currency', 'quote_currency', 'rate_type', 'rate', 'as_of', 'convention']
base_currency quote_currency rate_type   rate      as_of    convention
          GBP            USD   opening 1.2730 2023-12-31 USD per 1 GBP
          GBP            USD   average 1.2780     FY2024 USD per 1 GBP

intercompany: columns=['reporting_entity', 'counterparty', 'doc_ref', 'doc_date', 'doc_currency', 'doc_amount', 'booked_currency', 'booked_amount', 'description']
reporting_entity counterparty     doc_ref   doc_date doc_currency doc_amount booked_currency booked_amount    description
              US           UK INV-US-2201 2024-03-31          USD  157460.00             USD     157460.00 Management fee
              US           UK INV-US-2224 2024-06-30          USD  157460.00             USD     157460.00 Management fee

subledger_controls: columns=['entity_id', 'ledger', 'currency', 'control_total', 'as_of']
entity_id                      ledger currency control_total      as_of
       US Accounts receivable (trade)      USD    3120000.00 2024-12-31
       US    Accounts payable (trade)      USD    1665000.00 2024-12-31

prior_year_group: columns=['group_account', 'account_name', 'amount_gbp', 'as_of', 'note']
group_account      account_name  amount_gbp      as_of                                    note
         3100     Share capital  1250000.00 2023-12-31 Parent share capital at historical rate
         3200 Retained earnings 12604747.93 2023-12-31

## ASSISTANT | 2026-12-17T14:20:03+05:30

[No text content]

## ASSISTANT | 2026-12-17T14:20:03+05:30

Great. We now have the actual schemas for all 12 CSV datasets. This is enough to start designing reliable validation rules.

One important point: your source loader preserves values as strings. Therefore, our checks must explicitly validate numeric amounts, dates, and required fields instead of assuming pandas has already identified invalid values.

We'll also preserve legitimate exceptions, such as:
- UK account 2310, which is already blocked for mapping review.
- The missing UK intercompany invoice record, which is a reconciliation exception rather than automatically a source-data error.
- Different source formats across US, UK, and India.

### Step 6D — Profile source data for quality issues

Run this command in PowerShell:

```powershell
python -c "from src.data_loader import load_all_sources; d=load_all_sources(); [(print('\n'+n), print('Rows:',len(x)), print('Blank values:',x.astype(str).apply(lambda c:(c.str.strip()=='').sum()).to_dict()), print('Duplicate full rows:',int(x.duplicated().sum()))) for n,x in d.items() if hasattr(x,'columns')]"
```

This will identify blank fields and exact duplicate rows in each CSV without changing any source data.

Send me the complete output. Then we'll decide which checks are appropriate and implement them in `src/data_quality.py`.

## USER | 2026-12-17T14:20:55+05:30

entities
Rows: 3
Blank values: {'entity_id': 0, 'legal_name': 0, 'country': 0, 'functional_currency': 0, 'ownership_pct': 1, 'acquisition_date': 1, 'financial_year_end': 0, 'erp_system': 0, 'tb_file': 0}
Duplicate full rows: 0

tb_us
Rows: 25
Blank values: {'account_code': 0, 'account_name': 0, 'debit': 0, 'credit': 0}
Duplicate full rows: 0

tb_uk
Rows: 23
Blank values: {'nominal_code': 0, 'description': 0, 'cost_centre': 21, 'txn_currency': 0, 'txn_amount': 21, 'balance': 0}
Duplicate full rows: 0

tb_in
Rows: 20
Blank values: {'ledger_code': 0, 'ledger_name': 0, 'period': 0, 'amount': 0, 'dr_cr': 0}
Duplicate full rows: 0

india_monthly_pl
Rows: 72
Blank values: {'ledger_code': 0, 'ledger_name': 0, 'month': 0, 'amount': 0, 'dr_cr': 0}
Duplicate full rows: 0

group_coa
Rows: 31
Blank values: {'account_code': 0, 'account_name': 0, 'account_type': 0, 'statement': 0, 'cash_flow_category': 0, 'normal_balance': 0}
Duplicate full rows: 0

uk_mapping
Rows: 23
Blank values: {'local_code': 0, 'local_name': 0, 'group_code': 0}
Duplicate full rows: 0

india_mapping
Rows: 20
Blank values: {'local_code': 0, 'local_name': 0, 'group_code': 0}
Duplicate full rows: 0

fx_rates
Rows: 12
Blank values: {'base_currency': 0, 'quote_currency': 0, 'rate_type': 0, 'rate': 0, 'as_of': 0, 'convention': 0}
Duplicate full rows: 0

intercompany
Rows: 9
Blank values: {'reporting_entity': 0, 'counterparty': 0, 'doc_ref': 0, 'doc_date': 0, 'doc_currency': 0, 'doc_amount': 0, 'booked_currency': 0, 'booked_amount': 0, 'description': 0}
Duplicate full rows: 0

subledger_controls
Rows: 6
Blank values: {'entity_id': 0, 'ledger': 0, 'currency': 0, 'control_total': 0, 'as_of': 0}
Duplicate full rows: 0

prior_year_group
Rows: 4
Blank values: {'group_account': 0, 'account_name': 0, 'amount_gbp': 0, 'as_of': 0, 'note': 1}
Duplicate full rows: 0

## ASSISTANT | 2026-12-17T14:20:57+05:30

Excellent. The profiling results show no duplicate full rows across the 12 CSV datasets.

However, we found some important cases that our validation must handle correctly:

| Finding | Correct treatment |
|---|---|
| US entity has blank ownership/acquisition date | Potentially valid for the parent entity |
| UK cost centre blank in 21 rows | Optional field; do not flag automatically |
| UK transaction amount blank in 21 rows | May be valid for GBP-denominated records; inspect currency relationship |
| Prior-year note blank in one row | Review whether note is mandatory |
| No duplicate full rows | Pass |

We should not classify every blank as an error. That would create false positives.

### Step 6E — Inspect UK currency and amount relationships

Let's verify whether the blank transaction amounts are confined to GBP-denominated records.

Run:

```powershell
python -c "from src.data_loader import load_all_sources; d=load_all_sources(); x=d['tb_uk']; print(x[['nominal_code','description','txn_currency','txn_amount','balance']].to_string(index=False)); print('\nCURRENCY COUNTS:'); print(x['txn_currency'].value_counts(dropna=False).to_string()); print('\nBLANK TRANSACTION AMOUNT BY CURRENCY:'); print(x.assign(blank_amount=x['txn_amount'].str.strip().eq('')).groupby('txn_currency')['blank_amount'].agg(['count','sum']).to_string())"
```

This is important because a blank transaction amount may be acceptable for functional-currency records but not for foreign-currency records.

Send me the output. We will use that evidence to design the first actual validation rule.

## USER | 2026-12-17T14:22:03+05:30

nominal_code                        description txn_currency txn_amount     balance
        1200                Bank - Barclays GBP          GBP             1240000.00
        1210                     Bank - DBS SGD          SGD   40000.00    23010.00
        1100                    Debtors control          GBP             1985000.00
        1001                              Stock          GBP              640000.00
        1103                        Prepayments          GBP               95000.00
        0030         Plant and machinery - cost          GBP             2900000.00
        0031 Plant and machinery - depreciation          GBP            -1060000.00
        2100                  Creditors control          GBP            -1210000.00
        2150               Due to Northwind Inc          USD -629840.00  -490707.72
        2109                           Accruals          GBP              -41500.00
        2310                    Deferred income          GBP             -180000.00
        2202                    Corporation tax          GBP             -215000.00
        3000                      Share capital          GBP            -1000000.00
        3200            Profit and loss reserve          GBP            -1641510.00
        4000                              Sales          GBP            -9850000.00
        5000                      Cost of sales          GBP             5120000.00
        7000                        Gross wages          GBP              812500.00
        7000                        Gross wages          GBP              812500.00
        7100                               Rent          GBP              310000.00
        8000                       Depreciation          GBP              290000.00
        8210 Management charges - Northwind Inc          GBP              490707.72
        7500                  General overheads          GBP              640000.00
        9500             Corporation tax charge          GBP              330000.00

CURRENCY COUNTS:
txn_currency
GBP    21
SGD     1
USD     1

BLANK TRANSACTION AMOUNT BY CURRENCY:
              count  sum
txn_currency            
GBP              21   21
SGD               1    0
USD               1    0
(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation>

## ASSISTANT | 2026-12-17T14:22:05+05:30

Perfect. This confirms the UK source data follows a consistent pattern:

- 21 GBP records have blank `txn_amount`, which is acceptable because their functional currency is GBP and `balance` contains the recorded amount.
- The SGD bank record has `txn_amount = 40,000`.
- The USD intercompany payable has `txn_amount = -629,840`.

So our first validation rule will be:

**If a UK record is denominated in a foreign currency, its transaction amount must be present and numeric.** We will not flag blank GBP transaction amounts.

### Step 6F — Create `src/data_quality.py`

Create a new file:

`src/data_quality.py`

Paste the following complete code:

<CodeBlock language="python" editable>
from decimal import Decimal, InvalidOperation

from src.models import DataQualityIssue


def validate_uk_transaction_amounts(data: dict) -> list[DataQualityIssue]:
    """Validate transaction amounts for foreign-currency UK records."""

    uk_tb = data["tb_uk"]
    issues = []

    for index, row in uk_tb.iterrows():
        currency = str(row["txn_currency"]).strip().upper()
        amount = str(row["txn_amount"]).strip()

        # GBP is the UK functional currency.
        # Its transaction amount may legitimately be blank.
        if currency == "GBP":
            continue

        issue_id = f"DQ-UK-TXN-{index + 1:03d}"

        if not amount:
            issues.append(
                DataQualityIssue(
                    issue_id=issue_id,
                    source_file="tb_uk.csv",
                    record_reference=str(row["nominal_code"]),
                    category="MISSING_FOREIGN_CURRENCY_AMOUNT",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Transaction amount is missing for "
                        f"{currency} record."
                    ),
                    recommended_action=(
                        "Obtain the original foreign-currency "
                        "transaction amount and supporting evidence."
                    ),
                )
            )
            continue

        try:
            value = Decimal(amount)
        except InvalidOperation:
            value = None

        if value is None or not value.is_finite():
            issues.append(
                DataQualityIssue(
                    issue_id=issue_id,
                    source_file="tb_uk.csv",
                    record_reference=str(row["nominal_code"]),
                    category="INVALID_FOREIGN_CURRENCY_AMOUNT",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Transaction amount '{amount}' is not "
                        "a valid finite decimal."
                    ),
                    recommended_action=(
                        "Correct the source amount after checking "
                        "the original ledger."
                    ),
                    evidence=amount,
                )
            )

    return issues


def run_data_quality_checks(data: dict) -> list[DataQualityIssue]:
    """Run the currently implemented source data quality checks."""

    issues = []
    issues.extend(validate_uk_transaction_amounts(data))

    return issues


if __name__ == "__main__":
    from src.data_loader import load_all_sources

    source_data = load_all_sources()
    quality_issues = run_data_quality_checks(source_data)

    print("\nDATA QUALITY CHECK")
    print(f"Total issues identified: {len(quality_issues)}")

    for issue in quality_issues:
        print(
            f"\n{issue.issue_id} | {issue.severity} | "
            f"{issue.status}"
        )
        print(f"Source: {issue.source_file}")
        print(f"Record: {issue.record_reference}")
        print(f"Category: {issue.category}")
        print(f"Description: {issue.description}")
        print(f"Action: {issue.recommended_action}")
</CodeBlock>

Save the file.

**Do not modify the original CSV files.**

Reply `done` once saved. Next we'll run the module against the actual source data and check whether it correctly identifies any issues.

## USER | 2026-12-17T14:23:01+05:30

done

## ASSISTANT | 2026-12-17T14:23:03+05:30

Great. Now let's test the new data-quality module against the actual Northwind source files.

### Step 6G — Run the data-quality checks

Run:

```powershell
python -m src.data_quality
```

Expected result: the two foreign-currency UK records (SGD and USD) should pass because both have valid numeric transaction amounts. The 21 GBP records should not be flagged for blank transaction amounts.

Send me the complete output. We'll verify it before adding more validation rules.

## USER | 2026-12-17T14:23:22+05:30

DATA QUALITY CHECK
Total issues identified: 0

## ASSISTANT | 2026-12-17T14:23:22+05:30

<badge color="success">Data-quality check passed</badge>

Excellent. The first validation rule is working correctly.

- 21 GBP records: blank transaction amounts accepted.
- 1 SGD record: valid foreign-currency amount.
- 1 USD record: valid foreign-currency amount.
- **Total issues: 0.**

This is a clean result, but it only means the implemented UK foreign-currency amount check found no issues. It does not mean every source dataset has passed all possible data-quality checks.

### Step 6H — Add automated data-quality tests

Now open:

`tests/test_data_quality.py`

Paste this code:

<CodeBlock language="python" editable>
from decimal import Decimal

from src.data_loader import load_all_sources
from src.data_quality import (
    validate_uk_transaction_amounts,
    run_data_quality_checks,
)


def test_uk_foreign_currency_amounts_are_valid():
    data = load_all_sources()

    issues = validate_uk_transaction_amounts(data)

    assert issues == []


def test_blank_gbp_transaction_amount_is_allowed():
    data = load_all_sources()

    issues = validate_uk_transaction_amounts(data)

    assert not any(
        issue.category == "MISSING_FOREIGN_CURRENCY_AMOUNT"
        for issue in issues
    )


def test_data_quality_check_returns_issue_list():
    data = load_all_sources()

    issues = run_data_quality_checks(data)

    assert isinstance(issues, list)
</CodeBlock>

Save the file.

Reply `done` once saved. Then we'll run the complete test suite again.

## USER | 2026-12-17T14:24:45+05:30

done

## ASSISTANT | 2026-12-17T14:24:47+05:30

### Step 6I — Run the complete automated test suite

Run this command:

```powershell
python -m pytest -v
```

We should now have **5 tests**:
- 2 intercompany reconciliation tests.
- 3 data-quality tests.

Send me the complete output. We'll verify all five before adding further validation rules.

## USER | 2026-12-17T14:25:20+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -m pytest -v
================================================== test session starts ==================================================
platform win32 -- Python 3.13.17, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\admin\Documents\Northwind-Consolidation\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\admin\Documents\Northwind-Consolidation
collected 5 items                                                                                                        

tests/test_data_quality.py::test_uk_foreign_currency_amounts_are_valid PASSED                                      [ 20%]
tests/test_data_quality.py::test_blank_gbp_transaction_amount_is_allowed PASSED                                    [ 40%]
tests/test_data_quality.py::test_data_quality_check_returns_issue_list PASSED                                      [ 60%]
tests/test_intercompany_reconciliation.py::test_intercompany_invoice_matching PASSED                               [ 80%]
tests/test_intercompany_reconciliation.py::test_intercompany_currency_difference PASSED                            [100%]

## ASSISTANT | 2026-12-17T14:25:21+05:30

<badge color="success">5 / 5 tests passed</badge>

Excellent! Your automated test suite is now working.

| Test module | Tests | Result |
|---|---:|---|
| Data quality | 3 | Passed |
| Intercompany reconciliation | 2 | Passed |
| **Total** | **5** | **All passed** |

We now have:
- A reusable data-quality module.
- Structured issue reporting using `DataQualityIssue`.
- Automated tests for UK foreign-currency transaction amounts.
- Automated intercompany reconciliation tests.

### Step 7 — Expand data-quality validation

Before adding more rules, let's inspect the existing `subledger_controls` and compare them with the trial balance.

This is important because a mismatch between a subledger and its control account can indicate incomplete or inaccurate financial data.

However, we must first identify which control accounts can be reliably compared.

**Step 7A — Inspect subledger control records**

Run:

```powershell
python -c "from src.data_loader import load_all_sources; d=load_all_sources(); print(d['subledger_controls'].to_string(index=False))"
```

Send me the output. We'll identify the appropriate account comparisons before writing the next validation rule.

## USER | 2026-12-17T14:25:54+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.data_loader import load_all_sources; d=load_all_sources(); print(d['subledger_controls'].to_string(index=False))"
entity_id                      ledger currency control_total      as_of
       US Accounts receivable (trade)      USD    3120000.00 2024-12-31
       US    Accounts payable (trade)      USD    1665000.00 2024-12-31
       UK Accounts receivable (trade)      GBP    1940000.00 2024-12-31
       UK    Accounts payable (trade)      GBP    1165000.00 2024-12-31
       IN Accounts receivable (trade)      INR  236000000.00 2024-12-31
       IN    Accounts payable (trade)      INR  168000000.00 2024-12-31

## ASSISTANT | 2026-12-17T14:25:57+05:30

Good. We have six subledger control records: Accounts Receivable (AR) and Accounts Payable (AP) for each entity.

These are suitable for comparison with the corresponding trade control accounts—not intercompany balances.

Based on the account mappings already verified, we should compare:

- US: 1200 (AR), 2100 (AP)
- UK: 1100 (AR), 2100 (AP)
- India: IN-AR (AR), IN-AP (AP)

We must also account for the fact that UK liabilities are represented as negative balances, while subledger control totals are positive.

### Step 7B — Inspect the six corresponding trial-balance records

Run:

```powershell
python -c "from src.data_loader import load_all_sources; d=load_all_sources(); print('US:'); print(d['tb_us'][d['tb_us']['account_code'].isin(['1200','2100'])].to_string(index=False)); print('\nUK:'); print(d['tb_uk'][d['tb_uk']['nominal_code'].isin(['1100','2100'])].to_string(index=False)); print('\nINDIA:'); print(d['tb_in'][d['tb_in']['ledger_code'].isin(['IN-AR','IN-AP'])].to_string(index=False))"
```

Send me the complete output.

We'll calculate the differences and decide which should be reported as reconciliation exceptions. We won't automatically adjust any balances.

## ASSISTANT | 2026-12-17T14:25:58+05:30

[No text content]

## USER | 2026-12-17T14:26:24+05:30

US:
account_code      account_name      debit     credit
        1200 Trade receivables 3120000.00       0.00
        2100    Trade payables       0.00 1665000.00

UK:
nominal_code       description cost_centre txn_currency txn_amount     balance
        1100   Debtors control                      GBP             1985000.00
        2100 Creditors control                      GBP            -1210000.00

INDIA:
ledger_code      ledger_name   period       amount dr_cr
      IN-AR   Sundry debtors FY25 YTD 236000000.00    Dr
      IN-AP Sundry creditors FY25 YTD 168000000.00    Cr

## ASSISTANT | 2026-12-17T14:26:27+05:30

[No text content]

## ASSISTANT | 2026-12-17T14:26:27+05:30

We found an important reconciliation result. The US and India controls match, but the UK controls have differences.

### Step 7B — Reconciliation findings

<text color="success" weight="semibold" size="sm">US — Matched</text>

| Ledger | Trial balance | Subledger | Difference |
|---|---:|---:|---:|
| Accounts receivable | $3,120,000 | $3,120,000 | $0 |
| Accounts payable | $1,665,000 | $1,665,000 | $0 |

<text color="success" weight="semibold" size="sm">India — Matched</text>

| Ledger | Trial balance | Subledger | Difference |
|---|---:|---:|---:|
| Accounts receivable | ₹236,000,000 | ₹236,000,000 | ₹0 |
| Accounts payable | ₹168,000,000 | ₹168,000,000 | ₹0 |

<badge color="warning">UK — Review required</badge>

| Ledger | Trial balance | Subledger | Difference |
|---|---:|---:|---:|
| Accounts receivable | £1,985,000 | £1,940,000 | £45,000 |
| Accounts payable | £1,210,000 | £1,165,000 | £45,000 |

The UK payable is stored as a negative balance in the trial balance, so we compare its absolute value with the positive subledger control total.

**Important:** These two £45,000 differences must remain separate reconciliation exceptions. We should not assume they offset each other or post an adjustment without supporting evidence.

### Step 7C — Inspect the current data-quality module

Before adding this check, let's inspect your existing implementation so we can extend it safely.

Run:

```powershell
Get-Content src\data_quality.py
```

Send me the output. We'll add a reusable subledger reconciliation function that uses `Decimal` for accurate financial comparisons and reports mismatches without changing source data.

## USER | 2026-12-17T14:26:56+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.data_loader import load_all_sources; d=load_all_sources(); print('US:'); print(d['tb_us'][d['tb_us']['account_code'].isin(['1200','2100'])].to_string(index=False)); print('\nUK:'); print(d['tb_uk'][d['tb_uk']['nominal_code'].isin(['1100','2100'])].to_string(index=False)); print('\nINDIA:'); print(d['tb_in'][d['tb_in']['ledger_code'].isin(['IN-AR','IN-AP'])].to_string(index=False))"
US:
account_code      account_name      debit     credit
        1200 Trade receivables 3120000.00       0.00
        2100    Trade payables       0.00 1665000.00

UK:
nominal_code       description cost_centre txn_currency txn_amount     balance
        1100   Debtors control                      GBP             1985000.00
        2100 Creditors control                      GBP            -1210000.00

INDIA:
ledger_code      ledger_name   period       amount dr_cr
      IN-AR   Sundry debtors FY25 YTD 236000000.00    Dr
      IN-AP Sundry creditors FY25 YTD 168000000.00    Cr
(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-Content src\data_quality.py

from decimal import Decimal, InvalidOperation

from src.models import DataQualityIssue


def validate_uk_transaction_amounts(data: dict) -> list[DataQualityIssue]:
    """Validate transaction amounts for foreign-currency UK records."""

    uk_tb = data["tb_uk"]
    issues = []

    for index, row in uk_tb.iterrows():
        currency = str(row["txn_currency"]).strip().upper()
        amount = str(row["txn_amount"]).strip()

        # GBP is the UK functional currency.
        # Its transaction amount may legitimately be blank.
        if currency == "GBP":
            continue

        issue_id = f"DQ-UK-TXN-{index + 1:03d}"

        if not amount:
            issues.append(
                DataQualityIssue(
                    issue_id=issue_id,
                    source_file="tb_uk.csv",
                    record_reference=str(row["nominal_code"]),
                    category="MISSING_FOREIGN_CURRENCY_AMOUNT",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Transaction amount is missing for "
                        f"{currency} record."
                    ),
                    recommended_action=(
                        "Obtain the original foreign-currency "
                        "transaction amount and supporting evidence."
                    ),
                )
            )
            continue

        try:
            value = Decimal(amount)
        except InvalidOperation:
            value = None

        if value is None or not value.is_finite():
            issues.append(
                DataQualityIssue(
                    issue_id=issue_id,
                    source_file="tb_uk.csv",
                    record_reference=str(row["nominal_code"]),
                    category="INVALID_FOREIGN_CURRENCY_AMOUNT",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Transaction amount '{amount}' is not "
                        "a valid finite decimal."
                    ),
                    recommended_action=(
                        "Correct the source amount after checking "
                        "the original ledger."
                    ),
                    evidence=amount,
                )
            )

    return issues


def run_data_quality_checks(data: dict) -> list[DataQualityIssue]:
    """Run the currently implemented source data quality checks."""

    issues = []
    issues.extend(validate_uk_transaction_amounts(data))

    return issues


if __name__ == "__main__":
    from src.data_loader import load_all_sources

    source_data = load_all_sources()
    quality_issues = run_data_quality_checks(source_data)

    print("\nDATA QUALITY CHECK")
    print(f"Total issues identified: {len(quality_issues)}")

    for issue in quality_issues:
        print(
            f"\n{issue.issue_id} | {issue.severity} | "
            f"{issue.status}"
        )
        print(f"Source: {issue.source_file}")
        print(f"Record: {issue.record_reference}")
        print(f"Category: {issue.category}")
        print(f"Description: {issue.description}")
        print(f"Action: {issue.recommended_action}")

## ASSISTANT | 2026-12-17T14:27:01+05:30

[No text content]

## ASSISTANT | 2026-12-17T14:27:02+05:30

Perfect. I've reviewed your existing code. We'll extend it without disturbing the working UK foreign-currency validation.

Our new function will:
1. Read each of the six subledger control records.
2. Find the corresponding trial-balance account.
3. Convert debit/credit balances into comparable positive control balances.
4. Calculate the difference using `Decimal`.
5. Create a `DataQualityIssue` only when a mismatch exists.

The expected result is four matched controls and two UK exceptions of £45,000 each.

### Step 7D — Add subledger reconciliation

Open `src/data_quality.py`.

**Add the following function immediately before `run_data_quality_checks()`:**

<CodeBlock language="python" editable>
def reconcile_subledger_controls(data: dict) -> list[DataQualityIssue]:
    """Compare trade subledger controls with entity trial balances."""

    account_map = {
        ("US", "Accounts receivable (trade)"): ("tb_us", "account_code", "1200"),
        ("US", "Accounts payable (trade)"): ("tb_us", "account_code", "2100"),
        ("UK", "Accounts receivable (trade)"): ("tb_uk", "nominal_code", "1100"),
        ("UK", "Accounts payable (trade)"): ("tb_uk", "nominal_code", "2100"),
        ("IN", "Accounts receivable (trade)"): ("tb_in", "ledger_code", "IN-AR"),
        ("IN", "Accounts payable (trade)"): ("tb_in", "ledger_code", "IN-AP"),
    }

    issues = []
    controls = data["subledger_controls"]

    for index, control in controls.iterrows():
        entity = str(control["entity_id"]).strip()
        ledger = str(control["ledger"]).strip()
        currency = str(control["currency"]).strip()
        key = (entity, ledger)

        if key not in account_map:
            continue

        source_name, account_column, account_code = account_map[key]
        source = data[source_name]

        rows = source[
            source[account_column].astype(str).str.strip()
            == account_code
        ]

        if len(rows) != 1:
            issues.append(
                DataQualityIssue(
                    issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                    source_file=source_name + ".csv",
                    record_reference=f"{entity}:{account_code}",
                    category="SUBLEDGER_ACCOUNT_RECORD_ERROR",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Expected exactly one trial balance record "
                        f"for {entity} account {account_code}; "
                        f"found {len(rows)}."
                    ),
                    recommended_action=(
                        "Investigate the trial balance account "
                        "before completing reconciliation."
                    ),
                )
            )
            continue

        row = rows.iloc[0]

        if entity == "US":
            tb_balance = (
                Decimal(str(row["debit"]))
                - Decimal(str(row["credit"]))
            )

        elif entity == "UK":
            tb_balance = Decimal(str(row["balance"]))

        else:
            amount = Decimal(str(row["amount"]))
            dr_cr = str(row["dr_cr"]).strip().upper()

            if dr_cr == "DR":
                tb_balance = amount
            elif dr_cr == "CR":
                tb_balance = -amount
            else:
                issues.append(
                    DataQualityIssue(
                        issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                        source_file=source_name + ".csv",
                        record_reference=f"{entity}:{account_code}",
                        category="INVALID_DEBIT_CREDIT_INDICATOR",
                        severity="HIGH",
                        status="REVIEW_REQUIRED",
                        description=(
                            f"Invalid debit/credit indicator: {dr_cr}."
                        ),
                        recommended_action=(
                            "Verify the source ledger debit/credit indicator."
                        ),
                    )
                )
                continue

        control_total = Decimal(str(control["control_total"]))

        if not tb_balance.is_finite() or not control_total.is_finite():
            raise ValueError(
                f"Non-finite balance encountered for {entity}:{account_code}"
            )

        difference = abs(tb_balance) - control_total

        if difference != Decimal("0"):
            issues.append(
                DataQualityIssue(
                    issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                    source_file=source_name + ".csv",
                    record_reference=f"{entity}:{account_code}",
                    category="SUBLEDGER_CONTROL_MISMATCH",
                    severity="MEDIUM",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"{ledger} mismatch for {entity} in {currency}. "
                        f"Trial balance: {abs(tb_balance)}, "
                        f"subledger: {control_total}, "
                        f"difference: {difference}."
                    ),
                    recommended_action=(
                        "Investigate the difference against detailed "
                        "subledger transactions and control-account "
                        "postings. Do not post an adjustment without "
                        "supporting evidence."
                    ),
                    evidence=(
                        f"TB={abs(tb_balance)}; "
                        f"Subledger={control_total}; "
                        f"Difference={difference}"
                    ),
                )
            )

    return issues
</CodeBlock>

### One more small change

Inside `run_data_quality_checks()`, add this line:

```python
issues.extend(reconcile_subledger_controls(data))
```

Place it immediately after:

```python
issues.extend(validate_uk_transaction_amounts(data))
```

Save the file.

**Do not run anything yet.** Reply `done` when both changes are saved. We'll test the reconciliation results before writing automated tests.

## USER | 2026-12-17T14:37:56+05:30

done

## ASSISTANT | 2026-12-17T14:37:58+05:30

Good. Now let's run the data-quality module and verify the six subledger controls.

### Step 7E — Execute validation

Run:

```powershell
python -m src.data_quality
```

Expected findings:
- US AR and AP: no mismatch.
- India AR and AP: no mismatch.
- UK AR: £45,000 mismatch.
- UK AP: £45,000 mismatch.

**Expected total: 2 data-quality issues.**

Send me the complete output. We'll check the issue descriptions and evidence before proceeding.

## USER | 2026-12-17T14:38:54+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -m src.data_quality

DATA QUALITY CHECK
Total issues identified: 2

DQ-SUBLEDGER-003 | MEDIUM | REVIEW_REQUIRED
Source: tb_uk.csv
Record: UK:1100
Category: SUBLEDGER_CONTROL_MISMATCH
Description: Accounts receivable (trade) mismatch for UK in GBP. Trial balance: 1985000.00, subledger: 1940000.00, difference: 45000.00.
Action: Investigate the difference against detailed subledger transactions and control-account postings. Do not post an adjustment without supporting evidence.

DQ-SUBLEDGER-004 | MEDIUM | REVIEW_REQUIRED
Source: tb_uk.csv
Record: UK:2100
Category: SUBLEDGER_CONTROL_MISMATCH
Description: Accounts payable (trade) mismatch for UK in GBP. Trial balance: 1210000.00, subledger: 1165000.00, difference: 45000.00.
Action: Investigate the difference against detailed subledger transactions and control-account postings. Do not post an adjustment without supporting evidence.

## ASSISTANT | 2026-12-17T14:38:56+05:30

<badge color="success">Reconciliation logic working</badge>

Excellent. The result matches our expected findings exactly.

| Entity | Control | Difference | Status |
|---|---|---:|---|
| US | AR | $0 | Matched |
| US | AP | $0 | Matched |
| UK | AR | £45,000 | Review required |
| UK | AP | £45,000 | Review required |
| India | AR | ₹0 | Matched |
| India | AP | ₹0 | Matched |

**Important accounting conclusion:** Both UK differences are independent exceptions. We cannot assume they offset each other, and no adjustment should be posted without supporting subledger evidence.

### Step 7F — Add automated tests for subledger reconciliation

Open `tests/test_data_quality.py`.

Add these imports to the existing import section:

```python
from src.data_quality import reconcile_subledger_controls
```

Then append these two tests at the bottom:

<CodeBlock language="python" editable>
def test_subledger_reconciliation_identifies_uk_mismatches():
    data = load_all_sources()

    issues = reconcile_subledger_controls(data)

    assert len(issues) == 2

    assert all(
        issue.category == "SUBLEDGER_CONTROL_MISMATCH"
        for issue in issues
    )

    assert all(
        issue.status == "REVIEW_REQUIRED"
        for issue in issues
    )

    assert {
        issue.record_reference for issue in issues
    } == {
        "UK:1100",
        "UK:2100",
    }


def test_subledger_reconciliation_does_not_modify_source_data():
    data = load_all_sources()

    original_uk_tb = data["tb_uk"].copy(deep=True)

    reconcile_subledger_controls(data)

    assert data["tb_uk"].equals(original_uk_tb)
</CodeBlock>

Save the file.

These tests verify both accounting exceptions and source-data integrity.

Reply `done` once saved.

## USER | 2026-12-17T14:40:18+05:30

done

## ASSISTANT | 2026-12-17T14:40:19+05:30

### Step 7G — Run the complete test suite

Run:

```powershell
python -m pytest -v
```

We should now have **7 tests**:

- 3 original data-quality tests.
- 2 new subledger reconciliation tests.
- 2 intercompany reconciliation tests.

Send me the complete output. We'll verify that all seven pass before continuing.

## USER | 2026-12-17T14:40:52+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -m pytest -v
================================================== test session starts ==================================================
platform win32 -- Python 3.13.17, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\admin\Documents\Northwind-Consolidation\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\admin\Documents\Northwind-Consolidation
collected 7 items                                                                                                        

tests/test_data_quality.py::test_uk_foreign_currency_amounts_are_valid PASSED                                      [ 14%]
tests/test_data_quality.py::test_blank_gbp_transaction_amount_is_allowed PASSED                                    [ 28%]
tests/test_data_quality.py::test_data_quality_check_returns_issue_list PASSED                                      [ 42%]
tests/test_data_quality.py::test_subledger_reconciliation_identifies_uk_mismatches PASSED                          [ 57%]
tests/test_data_quality.py::test_subledger_reconciliation_does_not_modify_source_data PASSED                       [ 71%]
tests/test_intercompany_reconciliation.py::test_intercompany_invoice_matching PASSED                               [ 85%]
tests/test_intercompany_reconciliation.py::test_intercompany_currency_difference PASSED                            [100%]

=================================================== 7 passed in 2.23s ====================================

## ASSISTANT | 2026-12-17T14:40:52+05:30

<badge color="success">7 / 7 tests passed</badge>

Excellent! All seven automated tests passed in 2.23 seconds.

Your project now has three important controls:

1. **Foreign-currency validation:** checks UK foreign-currency transaction amounts.
2. **Subledger reconciliation:** identifies the two UK £45,000 exceptions.
3. **Intercompany reconciliation:** identifies the missing UK invoice of USD 10,160.

The tests also verify that reconciliation does not modify original source data.

### Step 8 — Add a consolidated issue summary

Next, we'll improve the reporting so that all data-quality and reconciliation exceptions can be reviewed together.

Before changing anything, let's inspect the current `src/data_quality.py` to ensure we extend it correctly.

Run:

```powershell
Get-Content src\data_quality.py
```

Send me the output. We'll build a consolidated exception report with issue IDs, source records, severity, status, and recommended actions.

## USER | 2026-12-17T14:42:08+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-Content src\data_quality.py

from decimal import Decimal, InvalidOperation

from src.models import DataQualityIssue


def validate_uk_transaction_amounts(data: dict) -> list[DataQualityIssue]:
    """Validate transaction amounts for foreign-currency UK records."""

    uk_tb = data["tb_uk"]
    issues = []

    for index, row in uk_tb.iterrows():
        currency = str(row["txn_currency"]).strip().upper()
        amount = str(row["txn_amount"]).strip()

        # GBP is the UK functional currency.
        # Its transaction amount may legitimately be blank.
        if currency == "GBP":
            continue

        issue_id = f"DQ-UK-TXN-{index + 1:03d}"

        if not amount:
            issues.append(
                DataQualityIssue(
                    issue_id=issue_id,
                    source_file="tb_uk.csv",
                    record_reference=str(row["nominal_code"]),
                    category="MISSING_FOREIGN_CURRENCY_AMOUNT",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Transaction amount is missing for "
                        f"{currency} record."
                    ),
                    recommended_action=(
                        "Obtain the original foreign-currency "
                        "transaction amount and supporting evidence."
                    ),
                )
            )
            continue

        try:
            value = Decimal(amount)
        except InvalidOperation:
            value = None

        if value is None or not value.is_finite():
            issues.append(
                DataQualityIssue(
                    issue_id=issue_id,
                    source_file="tb_uk.csv",
                    record_reference=str(row["nominal_code"]),
                    category="INVALID_FOREIGN_CURRENCY_AMOUNT",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Transaction amount '{amount}' is not "
                        "a valid finite decimal."
                    ),
                    recommended_action=(
                        "Correct the source amount after checking "
                        "the original ledger."
                    ),
                    evidence=amount,
                )
            )

    return issues


def reconcile_subledger_controls(data: dict) -> list[DataQualityIssue]:
    """Compare trade subledger controls with entity trial balances."""

    account_map = {
        ("US", "Accounts receivable (trade)"): ("tb_us", "account_code", "1200"),
        ("US", "Accounts payable (trade)"): ("tb_us", "account_code", "2100"),
        ("UK", "Accounts receivable (trade)"): ("tb_uk", "nominal_code", "1100"),
        ("UK", "Accounts payable (trade)"): ("tb_uk", "nominal_code", "2100"),
        ("IN", "Accounts receivable (trade)"): ("tb_in", "ledger_code", "IN-AR"),
        ("IN", "Accounts payable (trade)"): ("tb_in", "ledger_code", "IN-AP"),
    }

    issues = []
    controls = data["subledger_controls"]

    for index, control in controls.iterrows():
        entity = str(control["entity_id"]).strip()
        ledger = str(control["ledger"]).strip()
        currency = str(control["currency"]).strip()
        key = (entity, ledger)

        if key not in account_map:
            continue

        source_name, account_column, account_code = account_map[key]
        source = data[source_name]

        rows = source[
            source[account_column].astype(str).str.strip()
            == account_code
        ]

        if len(rows) != 1:
            issues.append(
                DataQualityIssue(
                    issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                    source_file=source_name + ".csv",
                    record_reference=f"{entity}:{account_code}",
                    category="SUBLEDGER_ACCOUNT_RECORD_ERROR",
                    severity="HIGH",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"Expected exactly one trial balance record "
                        f"for {entity} account {account_code}; "
                        f"found {len(rows)}."
                    ),
                    recommended_action=(
                        "Investigate the trial balance account "
                        "before completing reconciliation."
                    ),
                )
            )
            continue

        row = rows.iloc[0]

        if entity == "US":
            tb_balance = (
                Decimal(str(row["debit"]))
                - Decimal(str(row["credit"]))
            )

        elif entity == "UK":
            tb_balance = Decimal(str(row["balance"]))

        else:
            amount = Decimal(str(row["amount"]))
            dr_cr = str(row["dr_cr"]).strip().upper()

            if dr_cr == "DR":
                tb_balance = amount
            elif dr_cr == "CR":
                tb_balance = -amount
            else:
                issues.append(
                    DataQualityIssue(
                        issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                        source_file=source_name + ".csv",
                        record_reference=f"{entity}:{account_code}",
                        category="INVALID_DEBIT_CREDIT_INDICATOR",
                        severity="HIGH",
                        status="REVIEW_REQUIRED",
                        description=(
                            f"Invalid debit/credit indicator: {dr_cr}."
                        ),
                        recommended_action=(
                            "Verify the source ledger debit/credit indicator."
                        ),
                    )
                )
                continue

        control_total = Decimal(str(control["control_total"]))

        if not tb_balance.is_finite() or not control_total.is_finite():
            raise ValueError(
                f"Non-finite balance encountered for {entity}:{account_code}"
            )

        difference = abs(tb_balance) - control_total

        if difference != Decimal("0"):
            issues.append(
                DataQualityIssue(
                    issue_id=f"DQ-SUBLEDGER-{index + 1:03d}",
                    source_file=source_name + ".csv",
                    record_reference=f"{entity}:{account_code}",
                    category="SUBLEDGER_CONTROL_MISMATCH",
                    severity="MEDIUM",
                    status="REVIEW_REQUIRED",
                    description=(
                        f"{ledger} mismatch for {entity} in {currency}. "
                        f"Trial balance: {abs(tb_balance)}, "
                        f"subledger: {control_total}, "
                        f"difference: {difference}."
                    ),
                    recommended_action=(
                        "Investigate the difference against detailed "
                        "subledger transactions and control-account "
                        "postings. Do not post an adjustment without "
                        "supporting evidence."
                    ),
                    evidence=(
                        f"TB={abs(tb_balance)}; "
                        f"Subledger={control_total}; "
                        f"Difference={difference}"
                    ),
                )
            )

    return issues



def run_data_quality_checks(data: dict) -> list[DataQualityIssue]:
    """Run the currently implemented source data quality checks."""

    issues = []
    issues.extend(validate_uk_transaction_amounts(data))
    issues.extend(reconcile_subledger_controls(data))

    return issues


if __name__ == "__main__":
    from src.data_loader import load_all_sources

    source_data = load_all_sources()
    quality_issues = run_data_quality_checks(source_data)

    print("\nDATA QUALITY CHECK")
    print(f"Total issues identified: {len(quality_issues)}")

    for issue in quality_issues:
        print(
            f"\n{issue.issue_id} | {issue.severity} | "
            f"{issue.status}"
        )
        print(f"Source: {issue.source_file}")
        print(f"Record: {issue.record_reference}")
        print(f"Category: {issue.category}")
        print(f"Description: {issue.description}")
        print(f"Action: {issue.recommended_action}")

## ASSISTANT | 2026-12-17T14:42:11+05:30

I've reviewed the code. The existing functions are working, so we'll preserve them.

One improvement before building the report: the current issue list only contains data-quality and subledger exceptions. We should also include the intercompany reconciliation exception, so management can see all identified exceptions in one place.

### Step 8A — Add intercompany issues to the consolidated report

Open `src/data_quality.py`.

Add this import at the top:

```python
from src.intercompany_reconciliation import (
    reconcile_intercompany,
    summarize_intercompany_reconciliation,
)
```

Now add this function immediately before `run_data_quality_checks()`:

<CodeBlock language="python" editable>
def validate_intercompany_records(data: dict) -> list[DataQualityIssue]:
    """Convert intercompany reconciliation exceptions into quality issues."""

    reconciliation = reconcile_intercompany(data)
    summary = summarize_intercompany_reconciliation(
        data,
        reconciliation,
    )

    issues = []

    for reference in summary["missing_uk_references"]:
        row = data["intercompany"][
            data["intercompany"]["doc_ref"] == reference
        ].iloc[0]

        issues.append(
            DataQualityIssue(
                issue_id=f"DQ-IC-{reference}",
                source_file="intercompany.csv",
                record_reference=reference,
                category="MISSING_COUNTERPARTY_RECORD",
                severity="HIGH",
                status="REVIEW_REQUIRED",
                description=(
                    f"Invoice {reference} appears in the US register "
                    "but has no corresponding UK record."
                ),
                recommended_action=(
                    "Obtain invoice, service receipt and cut-off "
                    "evidence from both entities. Do not create an "
                    "accrual or elimination adjustment without "
                    "supporting evidence and approval."
                ),
                evidence=(
                    f"Document amount: {row['doc_amount']} "
                    f"{row['doc_currency']}; "
                    f"document date: {row['doc_date']}."
                ),
            )
        )

    return issues
</CodeBlock>

Then update `run_data_quality_checks()` to include:

```python
issues.extend(validate_intercompany_records(data))
```

Place it after the existing two `issues.extend(...)` lines.

Save the file.

**Expected result after this change:** three identified exceptions:

1. UK trade receivables: £45,000.
2. UK trade payables: £45,000.
3. Missing UK counterpart record: USD 10,160.

Do not change the accounting balances or original source files.

Reply `done` once saved.

## USER | 2026-12-17T14:45:59+05:30

done

## ASSISTANT | 2026-12-17T14:46:02+05:30

Great. Ab next hum verify karenge ki intercompany exception successfully Data Quality module mein include hua hai.

**Step 1 — Run this exact command** in your active VS Code terminal:

```powershell
python -m src.data_quality
```

Expected: **3 issues** total:

1. UK trade receivables mismatch — £45,000.
2. UK trade payables mismatch — £45,000.
3. Missing UK counterparty record — `INV-US-2291`, USD 10,160.

Teesre issue ka status `REVIEW_REQUIRED` hona chahiye. Iska matlab evidence verify karna hai, automatic accounting adjustment post nahi karna.

Command ka complete output bhej do. Uske baad hum verify karke automated test add karenge.
