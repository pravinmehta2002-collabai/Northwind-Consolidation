# Assignment Project Review (12)

Source: Original ChatGPT conversation export.
Messages are arranged chronologically.
Non-text attachment references are represented as placeholders.

## ASSISTANT | 2026-12-17T15:35:23+05:30

Great. Ab imports update ho gaye hain. Ab hum India subsidiary ka **post-acquisition profit calculate karke Parent (80%) aur NCI (20%) mein allocate** karenge.

`src/acquisition_accounting.py` ke bilkul end mein ye function add karo:

```python
def calculate_post_acquisition_profit(data: dict, fx_lookup: dict) -> dict:
    """Translate India's post-acquisition profit and allocate it to Parent/NCI."""

    _, post_acquisition = split_india_monthly_pl(
        data["india_monthly_pl"]
    )

    translated = translate_india_post_acquisition_pl(
        post_acquisition,
        fx_lookup,
    )

    profit_gbp = Decimal("0")

    for amount, dr_cr in zip(
        translated["amount_gbp_unrounded"],
        translated["dr_cr"],
    ):
        direction = str(dr_cr).strip().upper()

        if direction == "CR":
            profit_gbp += Decimal(str(amount))
        elif direction == "DR":
            profit_gbp -= Decimal(str(amount))
        else:
            raise ValueError(
                f"Unsupported debit/credit indicator: {dr_cr}"
            )

    allocation = allocate_india_profit(profit_gbp)

    return {
        "post_acquisition_profit_gbp": profit_gbp,
        "parent_share_gbp": allocation["parent_profit_gbp"],
        "nci_share_gbp": allocation["nci_profit_gbp"],
        "total_allocated_gbp": allocation["total_profit_gbp"],
        "translated_rows": len(translated),
    }
```

**Important:** Revenue (CR) ko positive aur expenses (DR) ko negative treat kiya hai. Isliye profit ka calculation accounting sign ke according hoga.

Save karo aur `done` bolo. Uske baad hum actual figures verify karenge.

## USER | 2026-12-17T15:36:34+05:30

Great. Ab imports update ho gaye hain. Ab hum India subsidiary ka **post-acquisition profit calculate karke Parent (80%) aur NCI (20%) mein allocate** karenge.



`src/acquisition_accounting.py` ke bilkul end mein ye function add karo:
```python
def calculate_post_acquisition_profit(data: dict, fx_lookup: dict) -> dict:    """Translate India's post-acquisition profit and allocate it to Parent/NCI."""    _, post_acquisition = split_india_monthly_pl(        data["india_monthly_pl"]    )    translated = translate_india_post_acquisition_pl(        post_acquisition,        fx_lookup,    )    profit_gbp = Decimal("0")    for amount, dr_cr in zip(        translated["amount_gbp_unrounded"],        translated["dr_cr"],    ):        direction = str(dr_cr).strip().upper()        if direction == "CR":            profit_gbp += Decimal(str(amount))        elif direction == "DR":            profit_gbp -= Decimal(str(amount))        else:            raise ValueError(                f"Unsupported debit/credit indicator: {dr_cr}"            )    allocation = allocate_india_profit(profit_gbp)    return {        "post_acquisition_profit_gbp": profit_gbp,        "parent_share_gbp": allocation["parent_profit_gbp"],        "nci_share_gbp": allocation["nci_profit_gbp"],        "total_allocated_gbp": allocation["total_profit_gbp"],        "translated_rows": len(translated),    }
```

**Important:** Revenue (CR) ko positive aur expenses (DR) ko negative treat kiya hai. Isliye profit ka calculation accounting sign ke according hoga.



Save karo aur `done` bolo. Uske baad hum actual figures verify karenge.

done hogya

## ASSISTANT | 2026-12-17T15:36:36+05:30

[No text content]

## ASSISTANT | 2026-12-17T15:36:36+05:30

Perfect. Ab function ko actual assignment data ke saath test karte hain.

PowerShell mein ye command run karo:

```powershell
python -c "from src.data_loader import load_all_sources; from src.fx_engine import build_fx_lookup; from src.acquisition_accounting import calculate_post_acquisition_profit; d=load_all_sources(); fx=build_fx_lookup(d['fx_rates']); r=calculate_post_acquisition_profit(d,fx); print('POST-ACQUISITION PROFIT:'); print('Profit GBP:', r['post_acquisition_profit_gbp']); print('Parent 80% GBP:', r['parent_share_gbp']); print('NCI 20% GBP:', r['nci_share_gbp']); print('Total allocated GBP:', r['total_allocated_gbp']); print('Translated rows:', r['translated_rows'])"
```

Expected figures approximately:

- Post-acquisition profit: **£389,640.03**
- Parent share (80%): **£311,712.02**
- NCI share (20%): **£77,928.01**
- Translated rows: **48**

Command ka actual output bhejo. Uske baad verify karenge ki allocation reconcile ho raha hai.

## USER | 2026-12-17T15:38:01+05:30

POST-ACQUISITION PROFIT:
Profit GBP: 389640.0282767334806543725937
Parent 80% GBP: 311712.0226213867845234980750
NCI 20% GBP: 77928.00565534669613087451874
Total allocated GBP: 389640.0282767334806543725937
Translated rows: 48

## ASSISTANT | 2026-12-17T15:38:02+05:30

Excellent! <badge color="success">Calculation verified</badge>

India ka post-acquisition profit aur ownership allocation sahi reconcile ho raha hai.

| Particulars | Exact GBP | Rounded GBP |
|---|---:|---:|
| Post-acquisition profit | 389,640.0283 | **389,640.03** |
| Parent share (80%) | 311,712.0226 | **311,712.02** |
| NCI share (20%) | 77,928.0057 | **77,928.01** |
| Total allocated | 389,640.0283 | **389,640.03** |

**Reconciliation:** Parent share + NCI share = total profit. No difference.

### Next step: Acquisition accounting integration

Ab hum acquisition-date net assets, consideration, goodwill aur year-end goodwill translation ko ek consolidated acquisition summary function mein integrate karenge. Ismein full-precision Decimal values preserve karenge aur rounding sirf reporting ke waqt karenge.

Pehle ek chhota check karte hain. Ye command run karo:

```powershell
Get-Content src\acquisition_accounting.py
```

File ka output bhejo. Main existing functions inspect karke next exact change bataunga, taaki koi calculation duplicate ya overwrite na ho.

## USER | 2026-12-17T15:38:41+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-Content src\acquisition_accounting.py

"""Acquisition accounting calculations for Northwind India."""

from decimal import Decimal

from src.config import (
    INDIA_ACQUISITION_DATE,
    INDIA_OWNERSHIP_PERCENTAGE,
    INDIA_NCI_PERCENTAGE,
)

from src.fx_engine import (
    get_fx_rate,
    round_currency,
    split_india_monthly_pl,
    translate_india_post_acquisition_pl,
    allocate_india_profit,
)


# Acquisition facts supported by acquisition_note.md.
ACQUISITION_CONSIDERATION_INR = Decimal("690000000")
ACQUISITION_SHARE_CAPITAL_INR = Decimal("250000000")
ACQUISITION_OPENING_RESERVES_INR = Decimal("410000000")
ACQUISITION_PRE_ACQUISITION_PROFIT_INR = Decimal("18000000")

ACQUISITION_NET_ASSETS_INR = (
    ACQUISITION_SHARE_CAPITAL_INR
    + ACQUISITION_OPENING_RESERVES_INR
    + ACQUISITION_PRE_ACQUISITION_PROFIT_INR
)


def get_acquisition_fx_rates(fx_lookup: dict) -> dict:
    """Return the acquisition-date spot rates needed for India."""

    usd_inr_spot = get_fx_rate(
        fx_lookup,
        "USD",
        "INR",
        "spot",
    )

    gbp_usd_spot = get_fx_rate(
        fx_lookup,
        "GBP",
        "USD",
        "spot",
    )

    if usd_inr_spot <= 0 or gbp_usd_spot <= 0:
        raise ValueError("Acquisition-date FX rates must be positive.")

    gbp_inr_spot = usd_inr_spot * gbp_usd_spot

    return {
        "usd_inr_spot": usd_inr_spot,
        "gbp_usd_spot": gbp_usd_spot,
        "gbp_inr_spot": gbp_inr_spot,
    }


def calculate_acquisition_consideration(
    fx_lookup: dict,
) -> dict:
    """Translate the INR acquisition consideration into USD and GBP."""

    rates = get_acquisition_fx_rates(fx_lookup)

    consideration_usd = (
        ACQUISITION_CONSIDERATION_INR
        / rates["usd_inr_spot"]
    )

    consideration_gbp = (
        consideration_usd
        / rates["gbp_usd_spot"]
    )

    return {
        "consideration_inr": ACQUISITION_CONSIDERATION_INR,
        "consideration_usd": consideration_usd,
        "consideration_gbp": round_currency(consideration_gbp),
        "fx_rates": rates,
    }


def calculate_acquisition_net_assets() -> dict:
    """Calculate acquisition-date net assets and ownership allocation."""

    ownership = (
    Decimal(str(INDIA_OWNERSHIP_PERCENTAGE))
    / Decimal("100")
    )
    nci_pct = (
        Decimal(str(INDIA_NCI_PERCENTAGE))
        / Decimal("100")
    )

    if ownership <= 0 or ownership >= 1:
        raise ValueError("Parent ownership must be between 0 and 1.")

    if nci_pct <= 0 or nci_pct >= 1:
        raise ValueError("NCI percentage must be between 0 and 1.")

    if ownership + nci_pct != Decimal("1"):
        raise ValueError("Parent ownership and NCI must total 100%.")

    parent_share_inr = ACQUISITION_NET_ASSETS_INR * ownership
    nci_inr = ACQUISITION_NET_ASSETS_INR * nci_pct

    return {
        "acquisition_date": INDIA_ACQUISITION_DATE,
        "net_assets_inr": ACQUISITION_NET_ASSETS_INR,
        "share_capital_inr": ACQUISITION_SHARE_CAPITAL_INR,
        "opening_reserves_inr": ACQUISITION_OPENING_RESERVES_INR,
        "pre_acquisition_profit_inr": (
            ACQUISITION_PRE_ACQUISITION_PROFIT_INR
        ),
        "ownership_pct": ownership,
        "nci_pct": nci_pct,
        "parent_share_net_assets_inr": parent_share_inr,
        "nci_net_assets_inr": nci_inr,
    }


def calculate_goodwill(
    fx_lookup: dict,
) -> dict:
    """Calculate acquisition-date goodwill in INR, USD and GBP."""

    consideration = calculate_acquisition_consideration(fx_lookup)
    net_assets = calculate_acquisition_net_assets()

    goodwill_inr = (
        consideration["consideration_inr"]
        - net_assets["parent_share_net_assets_inr"]
    )

    if goodwill_inr < 0:
        raise ValueError(
            "Negative goodwill identified. "
            "Review the acquisition accounting."
        )

    rates = consideration["fx_rates"]

    goodwill_usd = goodwill_inr / rates["usd_inr_spot"]
    goodwill_gbp = goodwill_usd / rates["gbp_usd_spot"]

    return {
        "goodwill_inr": goodwill_inr,
        "goodwill_usd": goodwill_usd,
        "goodwill_gbp_at_acquisition": round_currency(goodwill_gbp),
    }




def calculate_year_end_goodwill(
    fx_lookup: dict,
) -> dict:
    """Translate INR goodwill at the 31 December closing rate."""

    acquisition_goodwill = calculate_goodwill(fx_lookup)

    usd_inr_closing = get_fx_rate(
        fx_lookup,
        "USD",
        "INR",
        "closing",
    )

    gbp_usd_closing = get_fx_rate(
        fx_lookup,
        "GBP",
        "USD",
        "closing",
    )

    if usd_inr_closing <= 0 or gbp_usd_closing <= 0:
        raise ValueError("Closing FX rates must be positive.")

    goodwill_inr = acquisition_goodwill["goodwill_inr"]

    goodwill_usd_closing = goodwill_inr / usd_inr_closing

    goodwill_gbp_closing = (
        goodwill_usd_closing / gbp_usd_closing
    )

    goodwill_gbp_acquisition = (
        acquisition_goodwill["goodwill_gbp_at_acquisition"]
    )

    return {
        "goodwill_inr": goodwill_inr,
        "goodwill_usd_at_closing": goodwill_usd_closing,
        "goodwill_gbp_at_acquisition": goodwill_gbp_acquisition,
        "goodwill_gbp_at_year_end": round_currency(
            goodwill_gbp_closing
        ),
        "goodwill_translation_movement_gbp": round_currency(
            goodwill_gbp_closing - goodwill_gbp_acquisition
        ),
    }

def calculate_post_acquisition_profit(data: dict, fx_lookup: dict) -> dict:
    """Translate India's post-acquisition profit and allocate it to Parent/NCI."""

    _, post_acquisition = split_india_monthly_pl(
        data["india_monthly_pl"]
    )

    translated = translate_india_post_acquisition_pl(
        post_acquisition,
        fx_lookup,
    )

    profit_gbp = Decimal("0")

    for amount, dr_cr in zip(
        translated["amount_gbp_unrounded"],
        translated["dr_cr"],
    ):
        direction = str(dr_cr).strip().upper()

        if direction == "CR":
            profit_gbp += Decimal(str(amount))
        elif direction == "DR":
            profit_gbp -= Decimal(str(amount))
        else:
            raise ValueError(
                f"Unsupported debit/credit indicator: {dr_cr}"
            )

    allocation = allocate_india_profit(profit_gbp)

    return {
        "post_acquisition_profit_gbp": profit_gbp,
        "parent_share_gbp": allocation["parent_profit_gbp"],
        "nci_share_gbp": allocation["nci_profit_gbp"],
        "total_allocated_gbp": allocation["total_profit_gbp"],
        "translated_rows": len(translated),
    }

## ASSISTANT | 2026-12-17T15:38:44+05:30

File inspect kar li. Existing calculations ka structure sahi hai. Lekin ek important precision issue mila hai:

`calculate_year_end_goodwill()` acquisition-date goodwill ka already rounded GBP amount use kar raha hai. Isse goodwill translation movement mein rounding difference aa sakta hai.

**Pehle isi ko fix karte hain.** Baaki functions abhi change nahi karne.

### Step 1 — `calculate_goodwill()` mein precision preserve karo

Is function ke `return` block ko:

```python
    return {
        "goodwill_inr": goodwill_inr,
        "goodwill_usd": goodwill_usd,
        "goodwill_gbp_at_acquisition": round_currency(goodwill_gbp),
    }
```

Is updated block se replace karo:

```python
    return {
        "goodwill_inr": goodwill_inr,
        "goodwill_usd": goodwill_usd,
        "goodwill_gbp_unrounded": goodwill_gbp,
        "goodwill_gbp_at_acquisition": round_currency(goodwill_gbp),
    }
```

Isse exact Decimal value bhi preserve hogi aur reporting ke liye rounded value bhi available rahegi.

Save karke `done` bolo. Uske baad year-end movement calculation correct karenge.

## USER | 2026-12-17T15:40:05+05:30

done

## ASSISTANT | 2026-12-17T15:40:07+05:30

Good. Ab `calculate_year_end_goodwill()` mein ek chhota correction karna hai.

Is existing code ko find karo:

```python
    goodwill_gbp_acquisition = (
        acquisition_goodwill["goodwill_gbp_at_acquisition"]
    )
```

Isse replace karo:

```python
    goodwill_gbp_acquisition = (
        acquisition_goodwill["goodwill_gbp_unrounded"]
    )
```

Isse translation movement calculate karte waqt rounded value ke bajaye full-precision acquisition goodwill use hoga.

**Save karke `done` bolo.** Uske baad acquisition accounting ke saare calculations ek saath verify karenge.

## USER | 2026-12-17T17:21:09+05:30

done

## ASSISTANT | 2026-12-17T17:21:11+05:30

Great. Ab acquisition accounting ke calculations verify karte hain—consideration, acquisition-date net assets, goodwill, year-end goodwill aur NCI allocation.

PowerShell mein ye command run karo:

```powershell
python -c "from src.data_loader import load_all_sources; from src.fx_engine import build_fx_lookup; from src.acquisition_accounting import calculate_acquisition_consideration, calculate_acquisition_net_assets, calculate_goodwill, calculate_year_end_goodwill, calculate_post_acquisition_profit; d=load_all_sources(); fx=build_fx_lookup(d['fx_rates']); print('ACQUISITION CONSIDERATION:'); print(calculate_acquisition_consideration(fx)); print('\nACQUISITION DATE NET ASSETS:'); print(calculate_acquisition_net_assets()); print('\nGOODWILL AT ACQUISITION:'); print(calculate_goodwill(fx)); print('\nGOODWILL AT YEAR END:'); print(calculate_year_end_goodwill(fx)); print('\nPOST-ACQUISITION PROFIT:'); print(calculate_post_acquisition_profit(d,fx))"
```

Output bhejna. Main figures ko acquisition note, ownership percentages aur FX rates ke against check karunga—especially goodwill aur uske translation movement ko.

## USER | 2026-12-17T17:21:46+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.data_loader import load_all_sources; from src.fx_engine import build_fx_lookup; from src.acquisition_accounting import calculate_acquisition_consideration, calculate_acquisition_net_assets, calculate_goodwill, calculate_year_end_goodwill, calculate_post_acquisition_profit; d=load_all_sources(); fx=build_fx_lookup(d['fx_rates']); print('ACQUISITION CONSIDERATION:'); print(calculate_acquisition_consideration(fx)); print('\nACQUISITION DATE NET ASSETS:'); print(calculate_acquisition_net_assets()); print('\nGOODWILL AT ACQUISITION:'); print(calculate_goodwill(fx)); print('\nGOODWILL AT YEAR END:'); print(calculate_year_end_goodwill(fx)); print('\nPOST-ACQUISITION PROFIT:'); print(calculate_post_acquisition_profit(d,fx))"
ACQUISITION CONSIDERATION:
{'consideration_inr': Decimal('690000000'), 'consideration_usd': Decimal('8274373.426070272214893872167'), 'consideration_gbp': Decimal('6543593.06'), 'fx_rates': {'usd_inr_spot': Decimal('83.39'), 'gbp_usd_spot': Decimal('1.2645'), 'gbp_inr_spot': Decimal('105.446655')}}

ACQUISITION DATE NET ASSETS:
{'acquisition_date': datetime.date(2024, 7, 1), 'net_assets_inr': Decimal('678000000'), 'share_capital_inr': Decimal('250000000'), 'opening_reserves_inr': Decimal('410000000'), 'pre_acquisition_profit_inr': Decimal('18000000'), 'ownership_pct': Decimal('0.8'), 'nci_pct': Decimal('0.2'), 'parent_share_net_assets_inr': Decimal('542400000.0'), 'nci_net_assets_inr': Decimal('135600000.0')}

GOODWILL AT ACQUISITION:
{'goodwill_inr': Decimal('147600000.0'), 'goodwill_usd': Decimal('1769996.402446336491185993524'), 'goodwill_gbp_unrounded': Decimal('1399759.907035457881523126551'), 'goodwill_gbp_at_acquisition': Decimal('1399759.91')}

GOODWILL AT YEAR END:
{'goodwill_inr': Decimal('147600000.0'), 'goodwill_usd_at_closing': Decimal('1723896.285914505956552207428'), 'goodwill_gbp_at_acquisition': Decimal('1399759.907035457881523126551'), 'goodwill_gbp_at_year_end': Decimal('1375815.07'), 'goodwill_translation_movement_gbp': Decimal('-23944.83')}

POST-ACQUISITION PROFIT:
{'post_acquisition_profit_gbp': Decimal('389640.0282767334806543725937'), 'parent_share_gbp': Decimal('311712.0226213867845234980750'), 'nci_share_gbp': Decimal('77928.00565534669613087451874'), 'total_allocated_gbp': Decimal('389640.0282767334806543725937'), 'translated_rows': 48}

## ASSISTANT | 2026-12-17T17:21:46+05:30

Excellent! Saare five calculations successfully execute hue hain. Acquisition accounting ka initial calculation stage pass hai.

### 1. Verification results

<badge color="success">All calculations executed</badge>

| Calculation | Verified result |
|---|---:|
| Acquisition consideration | ₹690,000,000 |
| Consideration in USD | $8,274,373.43 |
| Consideration in GBP | £6,543,593.06 |
| Acquisition-date net assets | ₹678,000,000 |
| Parent share (80%) | ₹542,400,000 |
| NCI share (20%) | ₹135,600,000 |
| Goodwill at acquisition | ₹147,600,000 |
| Goodwill at acquisition (GBP) | £1,399,759.91 |
| Goodwill at year-end (GBP) | £1,375,815.07 |
| Goodwill translation movement | **-£23,944.83** |

### 2. Post-acquisition profit

| Particulars | GBP |
|---|---:|
| India post-acquisition profit | £389,640.03 |
| Parent share (80%) | £311,712.02 |
| NCI share (20%) | £77,928.01 |

All figures reconcile.

**Important accounting distinction:** The goodwill movement of -£23,944.83 is only one component of the foreign currency translation reserve (FCTR). It is not the complete FCTR calculation. We will calculate the subsidiary's net-asset translation separately.

### 3. Next step — acquisition accounting tests

Ab acquisition module ke liye automated tests banayenge, taaki future changes se goodwill, ownership allocation ya FX calculations silently incorrect na ho jayein.

Pehle existing test files check karo:

```powershell
Get-ChildItem tests
```

Output bhejo. Uske basis par existing test structure ke saath `test_acquisition_accounting.py` banayenge.

## USER | 2026-12-17T17:26:13+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.data_loader import load_all_sources; from src.fx_engine import build_fx_lookup; from src.acquisition_accounting import calculate_acquisition_consideration, calculate_acquisition_net_assets, calculate_goodwill, calculate_year_end_goodwill, calculate_post_acquisition_profit; d=load_all_sources(); fx=build_fx_lookup(d['fx_rates']); print('ACQUISITION CONSIDERATION:'); print(calculate_acquisition_consideration(fx)); print('\nACQUISITION DATE NET ASSETS:'); print(calculate_acquisition_net_assets()); print('\nGOODWILL AT ACQUISITION:'); print(calculate_goodwill(fx)); print('\nGOODWILL AT YEAR END:'); print(calculate_year_end_goodwill(fx)); print('\nPOST-ACQUISITION PROFIT:'); print(calculate_post_acquisition_profit(d,fx))"
ACQUISITION CONSIDERATION:
{'consideration_inr': Decimal('690000000'), 'consideration_usd': Decimal('8274373.426070272214893872167'), 'consideration_gbp': Decimal('6543593.06'), 'fx_rates': {'usd_inr_spot': Decimal('83.39'), 'gbp_usd_spot': Decimal('1.2645'), 'gbp_inr_spot': Decimal('105.446655')}}

ACQUISITION DATE NET ASSETS:
{'acquisition_date': datetime.date(2024, 7, 1), 'net_assets_inr': Decimal('678000000'), 'share_capital_inr': Decimal('250000000'), 'opening_reserves_inr': Decimal('410000000'), 'pre_acquisition_profit_inr': Decimal('18000000'), 'ownership_pct': Decimal('0.8'), 'nci_pct': Decimal('0.2'), 'parent_share_net_assets_inr': Decimal('542400000.0'), 'nci_net_assets_inr': Decimal('135600000.0')}

GOODWILL AT ACQUISITION:
{'goodwill_inr': Decimal('147600000.0'), 'goodwill_usd': Decimal('1769996.402446336491185993524'), 'goodwill_gbp_unrounded': Decimal('1399759.907035457881523126551'), 'goodwill_gbp_at_acquisition': Decimal('1399759.91')}

GOODWILL AT YEAR END:
{'goodwill_inr': Decimal('147600000.0'), 'goodwill_usd_at_closing': Decimal('1723896.285914505956552207428'), 'goodwill_gbp_at_acquisition': Decimal('1399759.907035457881523126551'), 'goodwill_gbp_at_year_end': Decimal('1375815.07'), 'goodwill_translation_movement_gbp': Decimal('-23944.83')}

POST-ACQUISITION PROFIT:
{'post_acquisition_profit_gbp': Decimal('389640.0282767334806543725937'), 'parent_share_gbp': Decimal('311712.0226213867845234980750'), 'nci_share_gbp': Decimal('77928.00565534669613087451874'), 'total_allocated_gbp': Decimal('389640.0282767334806543725937'), 'translated_rows': 48}
(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-ChildItem tests


    Directory: C:\Users\admin\Documents\Northwind-Consolidation\tests


Mode                 LastWriteTime         Length Name                                                                   
----                 -------------         ------ ----                                                                   
d-----        12/17/2026   2:49 PM                __pycache__                                                            
-a----        12/17/2026   2:50 PM           2138 test_data_quality.py                                                   
-a----        12/17/2026   2:20 PM           1161 test_intercompany_reconciliation.py

## ASSISTANT | 2026-12-17T17:26:18+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:26:18+05:30

Tests folder mein abhi 2 test files hain. Acquisition accounting ke liye alag test file banana best rahega.

### Step 1 — Create `tests/test_acquisition_accounting.py`

VS Code mein `tests` folder par right-click karke **New File** select karo. File ka naam rakho:

`test_acquisition_accounting.py`

Ismein ye complete code paste karo:

<CodeBlock language="python" editable>
from decimal import Decimal

from src.data_loader import load_all_sources
from src.fx_engine import build_fx_lookup
from src.acquisition_accounting import (
    calculate_acquisition_consideration,
    calculate_acquisition_net_assets,
    calculate_goodwill,
    calculate_year_end_goodwill,
    calculate_post_acquisition_profit,
)


def get_test_data():
    data = load_all_sources()
    fx_lookup = build_fx_lookup(data["fx_rates"])
    return data, fx_lookup


def test_acquisition_consideration():
    _, fx_lookup = get_test_data()

    result = calculate_acquisition_consideration(fx_lookup)

    assert result["consideration_inr"] == Decimal("690000000")
    assert result["consideration_usd"] == (
        Decimal("690000000") / Decimal("83.39")
    )
    assert result["consideration_gbp"] == Decimal("6543593.06")


def test_acquisition_net_assets_and_ownership():
    result = calculate_acquisition_net_assets()

    assert result["net_assets_inr"] == Decimal("678000000")
    assert result["parent_share_net_assets_inr"] == Decimal("542400000.0")
    assert result["nci_net_assets_inr"] == Decimal("135600000.0")
    assert result["ownership_pct"] == Decimal("0.8")
    assert result["nci_pct"] == Decimal("0.2")


def test_acquisition_goodwill():
    _, fx_lookup = get_test_data()

    result = calculate_goodwill(fx_lookup)

    assert result["goodwill_inr"] == Decimal("147600000.0")
    assert result["goodwill_gbp_at_acquisition"] == Decimal("1399759.91")
    assert result["goodwill_gbp_unrounded"] > Decimal("0")


def test_year_end_goodwill_translation():
    _, fx_lookup = get_test_data()

    result = calculate_year_end_goodwill(fx_lookup)

    assert result["goodwill_gbp_at_year_end"] == Decimal("1375815.07")

    expected_movement = (
        result["goodwill_gbp_at_year_end"]
        - result["goodwill_gbp_at_acquisition"]
    )

    # Movement is calculated using unrounded values.
    acquisition = calculate_goodwill(fx_lookup)
    closing = result["goodwill_gbp_at_year_end"]

    assert result["goodwill_translation_movement_gbp"] == (
        (Decimal("147600000") / Decimal("85.62") / Decimal("1.2530"))
        - acquisition["goodwill_gbp_unrounded"]
    ).quantize(Decimal("0.01"))

    assert expected_movement < Decimal("0")


def test_post_acquisition_profit_allocation():
    data, fx_lookup = get_test_data()

    result = calculate_post_acquisition_profit(data, fx_lookup)

    assert result["translated_rows"] == 48
    assert result["post_acquisition_profit_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("389640.03")

    assert result["parent_share_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("311712.02")

    assert result["nci_share_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("77928.01")

    assert result["total_allocated_gbp"] == (
        result["post_acquisition_profit_gbp"]
    )
</CodeBlock>

Save karne ke baad abhi test run mat karna. Sirf `done` bolo; main next step mein test ke expected precision ko verify karke command dunga.

## USER | 2026-12-17T17:27:12+05:30

done

## ASSISTANT | 2026-12-17T17:27:15+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:27:15+05:30

Good. Ab sirf acquisition accounting ke 5 automated tests run karo.

PowerShell command:

```powershell
python -m pytest tests/test_acquisition_accounting.py -v
```

Expected: **5 passed**.

Output bhejo. Agar koi failure aata hai toh pehle usko fix karenge; phir full project test suite run karenge.

## USER | 2026-12-17T17:27:53+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -m pytest tests/test_acquisition_accounting.py -v
================================================== test session starts ==================================================
platform win32 -- Python 3.13.17, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\admin\Documents\Northwind-Consolidation\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\admin\Documents\Northwind-Consolidation
collected 0 items

## ASSISTANT | 2026-12-17T17:27:56+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:27:56+05:30

Pytest ne error nahi diya, lekin **0 tests collect hue**. Iska matlab test functions execute hi nahi hue.

Possible reason: file galat folder mein save hui hai ya file empty hai.

Pehle ye command run karo:

```powershell
Get-ChildItem tests -Force
```

Output bhejo. Main confirm karunga ki `test_acquisition_accounting.py` correct location par hai aur pytest use detect kar sakta hai. Abhi koi code change mat karna.

## USER | 2026-12-17T17:28:32+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-ChildItem tests -Force


    Directory: C:\Users\admin\Documents\Northwind-Consolidation\tests


Mode                 LastWriteTime         Length Name                                                                   
----                 -------------         ------ ----                                                                   
d-----        12/17/2026   5:27 PM                __pycache__                                                            
-a----        12/17/2026   5:28 PM           2978 test_acquisition_accounting.py                                         
-a----        12/17/2026   2:50 PM           2138 test_data_quality.py                                                   
-a----        12/17/2026   2:20 PM           1161 test_intercompany_reconciliation.py

## ASSISTANT | 2026-12-17T17:28:36+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:28:36+05:30

File correct location par hai aur size bhi 2,978 bytes hai. Ab humein check karna hai ki test functions pytest ke naming rules follow kar rahe hain ya nahi.

Ye command run karo:

```powershell
Get-Content tests\test_acquisition_accounting.py
```

Pura output bhejo. Abhi file edit mat karna.

## USER | 2026-12-17T17:29:48+05:30

from decimal import Decimal

from src.data_loader import load_all_sources
from src.fx_engine import build_fx_lookup
from src.acquisition_accounting import (
    calculate_acquisition_consideration,
    calculate_acquisition_net_assets,
    calculate_goodwill,
    calculate_year_end_goodwill,
    calculate_post_acquisition_profit,
)


def get_test_data():
    data = load_all_sources()
    fx_lookup = build_fx_lookup(data["fx_rates"])
    return data, fx_lookup


def test_acquisition_consideration():
    _, fx_lookup = get_test_data()

    result = calculate_acquisition_consideration(fx_lookup)

    assert result["consideration_inr"] == Decimal("690000000")
    assert result["consideration_usd"] == (
        Decimal("690000000") / Decimal("83.39")
    )
    assert result["consideration_gbp"] == Decimal("6543593.06")


def test_acquisition_net_assets_and_ownership():
    result = calculate_acquisition_net_assets()

    assert result["net_assets_inr"] == Decimal("678000000")
    assert result["parent_share_net_assets_inr"] == Decimal("542400000.0")
    assert result["nci_net_assets_inr"] == Decimal("135600000.0")
    assert result["ownership_pct"] == Decimal("0.8")
    assert result["nci_pct"] == Decimal("0.2")


def test_acquisition_goodwill():
    _, fx_lookup = get_test_data()

    result = calculate_goodwill(fx_lookup)

    assert result["goodwill_inr"] == Decimal("147600000.0")
    assert result["goodwill_gbp_at_acquisition"] == Decimal("1399759.91")
    assert result["goodwill_gbp_unrounded"] > Decimal("0")


def test_year_end_goodwill_translation():
    _, fx_lookup = get_test_data()

    result = calculate_year_end_goodwill(fx_lookup)

    assert result["goodwill_gbp_at_year_end"] == Decimal("1375815.07")

    expected_movement = (
        result["goodwill_gbp_at_year_end"]
        - result["goodwill_gbp_at_acquisition"]
    )

    # Movement is calculated using unrounded values.
    acquisition = calculate_goodwill(fx_lookup)
    closing = result["goodwill_gbp_at_year_end"]

    assert result["goodwill_translation_movement_gbp"] == (
        (Decimal("147600000") / Decimal("85.62") / Decimal("1.2530"))
        - acquisition["goodwill_gbp_unrounded"]
    ).quantize(Decimal("0.01"))

    assert expected_movement < Decimal("0")


def test_post_acquisition_profit_allocation():
    data, fx_lookup = get_test_data()

    result = calculate_post_acquisition_profit(data, fx_lookup)

    assert result["translated_rows"] == 48
    assert result["post_acquisition_profit_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("389640.03")

    assert result["parent_share_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("311712.02")

    assert result["nci_share_gbp"].quantize(
        Decimal("0.01")
    ) == Decimal("77928.01")

    assert result["total_allocated_gbp"] == (
        result["post_acquisition_profit_gbp"]
    )

## ASSISTANT | 2026-12-17T17:29:49+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:29:49+05:30

Code check kar liya. File mein 5 test functions hain aur sabhi `test_` se start ho rahe hain. Naming bhi correct hai.

Ab pytest collection ka reason identify karte hain. Ye command run karo:

```powershell
python -m pytest tests/test_acquisition_accounting.py --collect-only -vv
```

Output bhejo. Isse pata chalega ki pytest file ko module ke roop mein load kar raha hai ya collection ke dauran skip kar raha hai.

**Abhi code mein koi change mat karna.**

## USER | 2026-12-17T17:30:54+05:30

================================================== test session starts ==================================================
platform win32 -- Python 3.13.17, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\admin\Documents\Northwind-Consolidation\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\admin\Documents\Northwind-Consolidation
collected 5 items                                                                                                        

<Dir Northwind-Consolidation>
  <Dir tests>
    <Module test_acquisition_accounting.py>
      <Function test_acquisition_consideration>
      <Function test_acquisition_net_assets_and_ownership>
      <Function test_acquisition_goodwill>
      <Function test_year_end_goodwill_translation>
      <Function test_post_acquisition_profit_allocation>

## ASSISTANT | 2026-12-17T17:30:55+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:30:55+05:30

Perfect! Ab pytest correctly detect kar raha hai **all 5 test functions**. Pehle `0 items` ka result transient/inconsistent tha; ab collection successful hai.

Ab actual tests execute karo:

```powershell
python -m pytest tests/test_acquisition_accounting.py -v
```

Expected: **5 passed**.

Output bhejo. Uske baad full test suite aur acquisition accounting ke next phase par jayenge.

## USER | 2026-12-17T17:32:13+05:30

platform win32 -- Python 3.13.17, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\admin\Documents\Northwind-Consolidation\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\admin\Documents\Northwind-Consolidation
collected 5 items                                                                                                        

tests/test_acquisition_accounting.py::test_acquisition_consideration PASSED                                        [ 20%]
tests/test_acquisition_accounting.py::test_acquisition_net_assets_and_ownership PASSED                             [ 40%]
tests/test_acquisition_accounting.py::test_acquisition_goodwill PASSED                                             [ 60%]
tests/test_acquisition_accounting.py::test_year_end_goodwill_translation PASSED                                    [ 80%]
tests/test_acquisition_accounting.py::test_post_acquisition_profit_allocation PASSED                               [100%]

## ASSISTANT | 2026-12-17T17:32:15+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:32:15+05:30

<badge color="success">5/5 tests passed</badge>

Excellent! Acquisition accounting ke five automated tests successfully pass ho gaye.

Verified:
- Acquisition consideration and FX conversion
- Acquisition-date net assets
- Parent/NCI ownership allocation
- Goodwill at acquisition
- Year-end goodwill translation
- Post-acquisition profit allocation

### Next step — Full project regression test

Ab check karenge ki acquisition module add karne se pehle ke modules par koi impact toh nahi pada.

Run:

```powershell
python -m pytest -v
```

Expected: **13 passed** (8 previous + 5 new).

Complete output bhejo. Uske baad hum FCTR (Foreign Currency Translation Reserve) calculation par kaam shuru karenge.

## USER | 2026-12-17T17:32:51+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -m pytest -v
================================================== test session starts ==================================================
platform win32 -- Python 3.13.17, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\admin\Documents\Northwind-Consolidation\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\admin\Documents\Northwind-Consolidation
collected 13 items                                                                                                       

tests/test_acquisition_accounting.py::test_acquisition_consideration PASSED                                        [  7%]
tests/test_acquisition_accounting.py::test_acquisition_net_assets_and_ownership PASSED                             [ 15%]
tests/test_acquisition_accounting.py::test_acquisition_goodwill PASSED                                             [ 23%]
tests/test_acquisition_accounting.py::test_year_end_goodwill_translation PASSED                                    [ 30%]
tests/test_acquisition_accounting.py::test_post_acquisition_profit_allocation PASSED                               [ 38%]
tests/test_data_quality.py::test_uk_foreign_currency_amounts_are_valid PASSED                                      [ 46%]
tests/test_data_quality.py::test_blank_gbp_transaction_amount_is_allowed PASSED                                    [ 53%]
tests/test_data_quality.py::test_data_quality_check_returns_issue_list PASSED                                      [ 61%]
tests/test_data_quality.py::test_subledger_reconciliation_identifies_uk_mismatches PASSED                          [ 69%]
tests/test_data_quality.py::test_subledger_reconciliation_does_not_modify_source_data PASSED                       [ 76%]
tests/test_data_quality.py::test_intercompany_missing_counterparty_is_reported PASSED                              [ 84%]
tests/test_intercompany_reconciliation.py::test_intercompany_invoice_matching PASSED                               [ 92%]
tests/test_intercompany_reconciliation.py::test_intercompany_currency_difference PASSED                            [100%]

## ASSISTANT | 2026-12-17T17:32:56+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:32:56+05:30

<badge color="success">13/13 tests passed</badge>

Excellent! Full project regression suite pass ho gayi. Acquisition accounting ke changes se existing data-quality aur intercompany tests par koi regression nahi aaya.

### Next phase: FCTR calculation

Ab hum **Foreign Currency Translation Reserve (FCTR)** calculate karenge. Ismein India subsidiary ke foreign-currency net assets, post-acquisition retained earnings aur goodwill translation ko account karna hoga.

Ek important distinction: acquisition-date net assets aur year-end net assets ko alag reconcile karna hai. Sirf goodwill ka FX movement complete FCTR nahi hota.

### Step 1 — India closing balances inspect karna

Pehle India ke mapped trial balance mein equity, assets aur liabilities ke exact balances inspect karte hain.

PowerShell mein ye command run karo:

```powershell
python -c "from src.data_loader import load_all_sources; from src.normalizer import normalize_trial_balances; from src.account_mapping import map_trial_balance; d=load_all_sources(); tb=map_trial_balance(normalize_trial_balances(d),d); india=tb[tb['entity_id']=='IN']; print(india[['account_code','account_name','group_account_code','group_account_name','debit','credit','mapping_status']].to_string(index=False))"
```

Output bhejo. Iske baad hum closing net assets aur historical-rate treatment ko verify karenge, bina kisi unsupported FCTR adjustment ko post kiye.

## USER | 2026-12-17T17:33:21+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.data_loader import load_all_sources; from src.normalizer import normalize_trial_balances; from src.account_mapping import map_trial_balance; d=load_all_sources(); tb=map_trial_balance(normalize_trial_balances(d),d); india=tb[tb['entity_id']=='IN']; print(india[['account_code','account_name','group_account_code','group_account_name','debit','credit','mapping_status']].to_string(index=False))"
account_code                              account_name group_account_code                                       group_account_name        debit       credit mapping_status
   IN-BNK-01                 HDFC Bank current account               1100                                Cash and cash equivalents 285000000.00            0         MAPPED
       IN-AR                            Sundry debtors               1200                                        Trade receivables 236000000.00            0         MAPPED
      IN-INV                            Stock-in-trade               1300                                                Inventory 158000000.00            0         MAPPED
      IN-PPE                       Plant and machinery               1500                     Property, plant and equipment - cost 520000000.00            0         MAPPED
      IN-ACD                  Accumulated depreciation               1510 Property, plant and equipment - accumulated depreciation            0 141000000.00         MAPPED
      IN-PRE                          Prepaid expenses               1400                                              Prepayments  24000000.00            0         MAPPED
       IN-AP                          Sundry creditors               2100                                           Trade payables            0 168000000.00         MAPPED
      IN-ACR                   Provisions and accruals               2200                                                 Accruals            0  41000000.00         MAPPED
      IN-TAX                        Income tax payable               2400                                       Income tax payable            0  33000000.00         MAPPED
       IN-TL                           Term loan - SBI               2500                                               Borrowings            0 120000000.00         MAPPED
       IN-SC                      Equity share capital               3100                                            Share capital            0 250000000.00         MAPPED
       IN-RE Reserves and surplus (opening 1 Apr 2024)               3200                                        Retained earnings            0 410000000.00         MAPPED
      IN-REV                   Revenue from operations               4100                                                  Revenue            0 642000000.00         MAPPED
     IN-COGS                Purchases and direct costs               5100                                            Cost of sales 371000000.00            0         MAPPED
      IN-EMP                  Employee benefit expense               6100                                              Staff costs  98000000.00            0         MAPPED
     IN-RENT                                      Rent               6200                                       Rent and occupancy  21000000.00            0         MAPPED
      IN-DEP             Depreciation and amortisation               6400                                             Depreciation  27000000.00            0         MAPPED
      IN-OTH                            Other expenses               6500                                 Other operating expenses  30000000.00            0         MAPPED
      IN-FIN                             Finance costs               7100                                            Finance costs   9600000.00            0         MAPPED
      IN-TXE                               Tax expense               8100                                       Income tax expense  25400000.00            0         MAPPED

## ASSISTANT | 2026-12-17T17:33:27+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:33:30+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:33:37+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:33:37+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:33:37+05:30

Good. India ke saare **20 mapped trial-balance accounts** inspect ho gaye hain. Koi blocked mapping India mein nahi hai.

Ek important finding: India ka closing net assets balance acquisition-date net assets se ₹42 million zyada hai. Ye July–December post-acquisition profit ₹42 million ke saath reconcile hona chahiye.

### Initial balance-sheet reconciliation

| Particulars | INR |
|---|---:|
| Total assets | 1,082,000,000 |
| Total liabilities | 362,000,000 |
| Closing net assets | **720,000,000** |
| Acquisition-date net assets | 678,000,000 |
| Increase after acquisition | **42,000,000** |

Ab FCTR calculate karne se pehle is reconciliation ko programmatically verify karenge.

### Step 2 — Closing net assets verification

Ye command run karo:

```powershell
python -c "from src.data_loader import load_all_sources; from src.normalizer import normalize_trial_balances; from src.account_mapping import map_trial_balance; from decimal import Decimal; d=load_all_sources(); tb=map_trial_balance(normalize_trial_balances(d),d); x=tb[tb['entity_id']=='IN']; assets=sum((Decimal(str(v)) for v in x[x['group_account_code'].isin(['1100','1200','1300','1400','1500'])]['debit']),Decimal('0'))-sum((Decimal(str(v)) for v in x[x['group_account_code'].isin(['1510'])]['credit']),Decimal('0')); liabilities=sum((Decimal(str(v)) for v in x[x['group_account_code'].isin(['2100','2200','2400','2500'])]['credit']),Decimal('0')); print('Total assets:',assets); print('Total liabilities:',liabilities); print('Closing net assets:',assets-liabilities); print('Acquisition net assets:',Decimal('678000000')); print('Post-acquisition movement:',assets-liabilities-Decimal('678000000'))"
```

Expected closing net assets: **₹720,000,000**.

Output bhejo. Uske baad FCTR ko net-asset translation aur goodwill translation mein separately calculate karenge, including Parent/NCI attribution.

## USER | 2026-12-17T17:34:07+05:30

Total assets: 1082000000.00
Total liabilities: 362000000.00
Closing net assets: 720000000.00
Acquisition net assets: 678000000
Post-acquisition movement: 42000000.00

## ASSISTANT | 2026-12-17T17:34:08+05:30

Perfect. <badge color="success">Net assets reconciled</badge>

India closing net assets ₹720 million hain, aur acquisition-date net assets ₹678 million. Difference ₹42 million hai, jo July–December post-acquisition profit se exactly match karta hai.

Ab FCTR calculation ke liye ek important accounting point verify karna hai:

- Acquisition-date net assets: historical acquisition-date rate.
- Post-acquisition profit: monthly/period average rates, already translated.
- Closing net assets: closing rate.
- Goodwill: closing rate, separately translated.

**Ek correction in approach:** Humein FCTR ko sirf closing net assets minus acquisition net assets se calculate nahi karna chahiye. Ismein post-acquisition profit already translated at average rates aur acquisition-date net assets translated at historical rates ka effect adjust karna hoga.

### Next step — opening equity / historical balances

Pehle India ke acquisition-date net assets ke components aur FX rate convention verify karenge. Ye command run karo:

```powershell
python -c "from src.data_loader import load_all_sources; from src.fx_engine import build_fx_lookup; d=load_all_sources(); fx=build_fx_lookup(d['fx_rates']); print('INDIA EQUITY / ACQUISITION FACTS:'); print(d['acquisition_note']); print('\nRELEVANT FX RATES:'); [print(k,v) for k,v in fx.items() if k[0] in ('GBP','USD') and k[1] in ('USD','INR') and k[2] in ('spot','closing','average','h2_average')]"
```

Output bhejo. Isse hum FCTR ka correct calculation design karenge, aur historical reserve ko galti se current-year profit ya goodwill mein double-count nahi karenge.

## USER | 2026-12-17T17:34:34+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.data_loader import load_all_sources; from src.fx_engine import build_fx_lookup; d=load_all_sources(); fx=build_fx_lookup(d['fx_rates']); print('INDIA EQUITY / ACQUISITION FACTS:'); print(d['acquisition_note']); print('\nRELEVANT FX RATES:'); [print(k,v) for k,v in fx.items() if k[0] in ('GBP','USD') and k[1] in ('USD','INR') and k[2] in ('spot','closing','average','h2_average')]"
INDIA EQUITY / ACQUISITION FACTS:
# Acquisition of Northwind India Pvt Ltd

- **Completion date:** 1 July 2024
- **Interest acquired:** 80% of the equity share capital
- **Consideration:** INR 690,000,000, paid in cash on completion by Northwind Inc.
  Northwind Inc. recorded the investment in USD at the spot rate on the completion date.
- **Net assets at completion** (from the completion accounts, INR):

| Item | INR |
| --- | --- |
| Equity share capital | 250,000,000 |
| Reserves and surplus at 1 April 2024 | 410,000,000 |
| Profit for 1 April to 30 June 2024 | 18,000,000 |
| **Net assets at completion** | **678,000,000** |

- Fair values of identifiable assets and liabilities equal their book values. No fair value adjustments.
- Northwind India's financial year runs from 1 April to 31 March.


RELEVANT FX RATES:
('GBP', 'USD', 'average') 1.2780
('GBP', 'USD', 'h2_average') 1.2840
('GBP', 'USD', 'spot') 1.2645
('GBP', 'USD', 'closing') 1.2530
('USD', 'INR', 'average') 83.68
('USD', 'INR', 'h2_average') 83.95
('USD', 'INR', 'spot') 83.39
('USD', 'INR', 'closing') 85.62

## ASSISTANT | 2026-12-17T17:34:35+05:30

Excellent. Ab acquisition note aur FX rates dono confirm ho gaye. FCTR ke liye required historical aur closing rates available hain.

Ek important accounting decision: **India ka ₹410m opening reserves acquisition-date net assets ka part hai.** Isko parent ke pre-existing group retained earnings ke saath mix nahi karna hai. India ke acquisition-date net assets par consolidation calculation separately hogi.

### Confirmed FX rates

| Rate | Value |
|---|---:|
| USD/INR acquisition spot | 83.39 |
| GBP/USD acquisition spot | 1.2645 |
| USD/INR closing | 85.62 |
| GBP/USD closing | 1.2530 |
| USD/INR H2 average | 83.95 |
| GBP/USD H2 average | 1.2840 |

### Next step — inspect prior-year group balances

FCTR aur consolidated equity reconciliation ke liye opening group balances bhi chahiye.

Ye command run karo:

```powershell
python -c "from src.data_loader import load_all_sources; d=load_all_sources(); print(d['prior_year_group'].to_string(index=False))"
```

Output bhejo.

Uske baad hum calculate karenge:

1. India acquisition-date net assets at historical rate.
2. Post-acquisition profit translated at H2 average rate.
3. Closing net assets at closing rate.
4. Goodwill translation movement.
5. Total FCTR and its attribution between parent and NCI.

Abhi koi FCTR journal post nahi karenge; pehle calculation aur reconciliation establish karenge.

## USER | 2026-12-17T17:34:56+05:30

group_account             account_name  amount_gbp      as_of                                      note
         3100            Share capital  1250000.00 2023-12-31   Parent share capital at historical rate
         3200        Retained earnings 12604747.93 2023-12-31                                          
         3300      Translation reserve   412350.00 2023-12-31      Attributable to owners of the parent
         3400 Non-controlling interest        0.00 2023-12-31 No non-controlling interests at this date

## ASSISTANT | 2026-12-17T17:35:02+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:35:04+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:35:14+05:30

Excellent. Ab humein opening group equity bhi mil gayi hai. Isse India ke FCTR ko parent ke existing group reserves se separate rakh sakte hain.

Ek important distinction: 31 December 2023 ka **£412,350 translation reserve** parent ke opening group balance ka part hai. Ye India acquisition ke FCTR mein dobara include nahi hoga.

## India FCTR — preliminary calculation

FX rates aur verified balances use karke preliminary calculation:

| Component | GBP |
|---|---:|
| Acquisition-date net assets: ₹678m at acquisition spot | £6,429,791.44 |
| Closing net assets: ₹720m at closing rate | £6,711,293.04 |
| Post-acquisition profit at H2 average rate | £389,640.03 |
| Net-asset translation difference | **-£108,138.43** |
| Goodwill translation movement | **-£23,944.83** |
| Total India translation difference | **-£132,083.27** |

The net-asset translation difference is calculated after deducting the post-acquisition profit already translated at the H2 average rate. This avoids counting that profit twice.

### Preliminary attribution

Because goodwill is measured using proportionate NCI, its translation movement is attributable to the parent. Net-asset translation is shared 80:20.

| Attribution | GBP |
|---|---:|
| Parent: 80% net-asset translation | -£86,510.75 |
| Parent: goodwill translation | -£23,944.83 |
| **Total parent FCTR** | **-£110,455.58** |
| **NCI FCTR** | **-£21,627.69** |
| **Total** | **-£132,083.27** |

These are preliminary calculations, not posted consolidation entries.

### Next step — inspect account classification

We should derive closing net assets from the actual mapped trial balance rather than hardcode ₹720m.

Run:

```powershell
Get-Content src\fx_engine.py | Select-String -Pattern "def add_account_classification" -Context 0,40
```

Output bhejo. Uske basis par FCTR function ko actual account classifications se connect karenge.

## ASSISTANT | 2026-12-17T17:35:15+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:35:17+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:35:17+05:30

[No text content]

## USER | 2026-12-17T17:35:42+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> Get-Content src\fx_engine.py | Select-String -Pattern "def add_account_classification" -Context 0,40

> def add_account_classification(mapped_tb, group_coa):
      """Add group account names and classifications to mapped trial balances."""
  
      account_lookup = build_group_account_lookup(group_coa)
  
      result = mapped_tb.copy()
  
      result["group_account_code"] = (
          result["group_account_code"].astype("string")
      )
  
      result["account_type"] = result["group_account_code"].map(
          lambda code: account_lookup.get(code, {}).get("account_type")
      )
  
      return result
  
  def get_translation_rate_type(entity_id, account_type):
      """Determine the applicable group translation treatment."""
  
      # UK functional currency is already GBP.
      if entity_id == "UK":
          return "functional"
  
      if account_type in ("Asset", "Liability"):
          return "closing"
  
      if account_type in ("Revenue", "Expense"):
  
          if entity_id == "US":
              return "average"
  
          if entity_id == "IN":
              return "h2_average"
  
      if account_type == "Equity":
          return "historical_review"
  
      return "blocked"
  
  def split_india_monthly_pl(monthly_pl):

## ASSISTANT | 2026-12-17T17:35:50+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:35:55+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:35:56+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:35:56+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:35:56+05:30

Code inspect kar liya. `add_account_classification()` mapped trial balance mein `account_type` add karta hai, aur isi classification se assets/liabilities identify kar sakte hain.

**Lekin FCTR se pehle ek important correction zaroori hai.**

Pichhle ₹720m closing net assets calculation mein humne original India TB use kiya tha. Project mein 15 validation-clear journals bhi hain, jinmein India ke 5 journals hain. Unka net effect closing net assets ko change kar sakta hai.

Isliye abhi jo **-£132,083.27 preliminary FCTR** nikala tha, use final figure nahi maanenge. Humein adjusted TB se calculation dobara karni chahiye.

### Next step — adjusted TB ka structure inspect karo

Ye command run karo:

```powershell
Get-Content src\trial_balance.py
```

Output bhejo. Main check karunga ki FCTR mein original TB ke bajaye adjusted TB kaise safely use karna hai, aur validation-clear journals ki approval limitation ko bhi preserve karenge.

## USER | 2026-12-17T17:36:19+05:30

import pandas as pd

from src.normalizer import normalize_trial_balances
from src.account_mapping import map_trial_balance
from src.journal_processor import prepare_journal_entries


def build_adjusted_trial_balance(data: dict) -> pd.DataFrame:
    """Combine original mapped TB with validation-clear journal rows.

    Original source data remains unchanged.
    """

    original_tb = map_trial_balance(
        normalize_trial_balances(data),
        data,
    ).copy()

    journal_rows = prepare_journal_entries(data)

    # Preserve audit metadata for original TB records.
    metadata_columns = [
        "journal_id",
        "journal_date",
        "journal_description",
        "prepared_by",
    ]

    for column in metadata_columns:
        original_tb[column] = ""

    # Combine without modifying the original DataFrame.
    adjusted_tb = pd.concat(
        [original_tb, journal_rows],
        ignore_index=True,
        sort=False,
    )

    return adjusted_tb

## ASSISTANT | 2026-12-17T17:36:23+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:36:23+05:30

Ab structure clear hai. `build_adjusted_trial_balance(data)` original mapped TB ke saath 15 validation-clear journals add karta hai, including India ke 5 journals.

Isliye FCTR ke liye adjusted TB use karna zyada appropriate hoga. Lekin ek accounting distinction maintain karenge: journal validation-clear hona formal approval ka proof nahi hai. Final consolidation se pehle approval status disclose karna hoga.

### Step 1 — Adjusted India balances inspect karo

Ye command run karo:

```powershell
python -c "from src.data_loader import load_all_sources; from src.trial_balance import build_adjusted_trial_balance; from src.fx_engine import add_account_classification; d=load_all_sources(); tb=build_adjusted_trial_balance(d); tb=add_account_classification(tb,d['group_coa']); x=tb[tb['entity_id']=='IN']; print('ADJUSTED INDIA TB:'); print(x.groupby(['group_account_code','group_account_name','account_type'],dropna=False)[['debit','credit']].sum().to_string()); print('\nTOTAL DEBIT:',x['debit'].sum()); print('TOTAL CREDIT:',x['credit'].sum())"
```

Output bhejo.

Isse pata chalega ki India ke adjusted assets, liabilities, equity aur P&L balances kya hain. Phir hum post-acquisition journals ko profit translation mein double-count kiye bina FCTR calculate karenge.

## USER | 2026-12-17T17:36:49+05:30

ADJUSTED INDIA TB:
                                                                                                 debit        credit
group_account_code group_account_name                                       account_type                            
1100               Cash and cash equivalents                                Asset         285000000.00             0
1200               Trade receivables                                        Asset         236000000.00             0
1300               Inventory                                                Asset         158000000.00             0
1400               Prepayments                                              Asset          24000000.00             0
1500               Property, plant and equipment - cost                     Asset         520000000.00             0
1510               Property, plant and equipment - accumulated depreciation Asset                 0.00  143250000.00
2100               Trade payables                                           Liability                0  168000000.00
2200               Accruals                                                 Liability             0.00   47950000.00
2400               Income tax payable                                       Liability                0   33000000.00
2500               Borrowings                                               Liability                0  120000000.00
3100               Share capital                                            Equity                   0  250000000.00
3200               Retained earnings                                        Equity                   0  410000000.00
4100               Revenue                                                  Revenue                  0  642000000.00
5100               Cost of sales                                            Expense       372100000.00          0.00
6100               Staff costs                                              Expense       100400000.00          0.00
6200               Rent and occupancy                                       Expense        21000000.00             0
6400               Depreciation                                             Expense        29250000.00          0.00
6500               Other operating expenses                                 Expense        31850000.00    1100000.00
7100               Finance costs                                            Expense        12300000.00          0.00
8100               Income tax expense                                       Expense        25400000.00             0

TOTAL DEBIT: 1815300000.00
TOTAL CREDIT: 1815300000.00

## ASSISTANT | 2026-12-17T17:36:56+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:36:57+05:30

Ab adjusted India TB reconcile ho gaya hai: total debit aur credit dono **₹1,815,300,000** hain.

Lekin ek important finding mili hai: validation-clear India journals ne closing balances change kiye hain.

| Particulars | Original TB | Adjusted TB |
|---|---:|---:|
| Accumulated depreciation | ₹141.00m | ₹143.25m |
| Accruals | ₹41.00m | ₹47.95m |
| Other operating expenses (net) | ₹30.00m | ₹30.75m |
| Staff costs | ₹98.00m | ₹100.40m |
| Finance costs | ₹9.60m | ₹12.30m |

In journal adjustments ka net profit impact **₹9.2 million reduction** hai. Isliye original ₹42m post-acquisition profit ko adjusted closing net assets ke saath use karna incorrect hoga.

Preliminary adjusted reconciliation:

- Closing net assets: ₹710.8m
- Acquisition-date net assets: ₹678m
- Post-acquisition movement: ₹32.8m

Abhi FCTR final nahi karenge, kyunki pehle journal dates aur accounting periods confirm karne hain.

### Next step — verify India journal dates

Ye command run karo:

```powershell
python -c "from src.data_loader import load_all_sources; d=load_all_sources(); [print('\n',e['id'],e['date'],e['description'],'\n',e['lines']) for e in d['adjustments']['entries'] if e['entity']=='IN']"
```

Isse verify hoga ki ₹9.2m adjustment kaunse dates aur periods se related hai.

Uske baad hum:
1. Adjusted post-acquisition profit calculate karenge.
2. Us profit ko GBP mein translate karenge.
3. Closing net assets aur FCTR ko reconcile karenge.
4. Parent aur NCI attribution verify karenge.

**Abhi existing acquisition function ko change mat karna.**

## ASSISTANT | 2026-12-17T17:36:59+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:37:00+05:30

[No text content]

## USER | 2026-12-17T17:37:24+05:30

JE-012 2024-12-31 Accrue December power and fuel 
 [{'account': 'IN-OTH', 'debit': '1850000.00', 'credit': '0.00'}, {'account': 'IN-ACR', 'debit': '0.00', 'credit': '1850000.00'}]

 JE-013 2024-12-31 Gratuity provision for the half year 
 [{'account': 'IN-EMP', 'debit': '2400000.00', 'credit': '0.00'}, {'account': 'IN-ACR', 'debit': '0.00', 'credit': '2400000.00'}]

 JE-015 2024-12-31 Reclassify inward freight to direct costs 
 [{'account': 'IN-COGS', 'debit': '1100000.00', 'credit': '0.00'}, {'account': 'IN-OTH', 'debit': '0.00', 'credit': '1100000.00'}]

 JE-016 2024-12-31 Book GST input tax credit on December purchases 
 [{'account': 'IN-GST-ITC', 'debit': '540000.00', 'credit': '0.00'}, {'account': 'IN-AP', 'debit': '0.00', 'credit': '540000.00'}]

 JE-018 2024-12-31 Accrue Q3 interest on SBI term loan 
 [{'account': 'IN-FIN', 'debit': '2700000.00', 'credit': '0.00'}, {'account': 'IN-ACR', 'debit': '0.00', 'credit': '2700000.00'}]

 JE-020 2024-12-31 December depreciation 
 [{'account': 'IN-DEP', 'debit': '2250000.00', 'credit': '0.00'}, {'account': 'IN-ACD', 'debit': '0.00', 'credit': '2250000.00'}]

## ASSISTANT | 2026-12-17T17:37:30+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:37:40+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:37:53+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:37:53+05:30

[No text content]

## ASSISTANT | 2026-12-17T17:37:53+05:30

Good, ab journal dates confirm ho gayi hain. **All five India journals included in the adjusted TB are dated 31 December 2024**, so they are post-acquisition adjustments.

One important exception:

- JE-012, 013, 015, 018 and 020: validation-clear and included in the working adjusted TB.
- JE-016: blocked because `IN-GST-ITC` is unmapped; excluded from the adjusted TB. It must remain a review item.

## Adjusted FCTR calculation

Using the adjusted figures and the supplied FX rates:

| Calculation | GBP |
|---|---:|
| Acquisition-date net assets (₹678m at acquisition spot) | £6,429,791.44 |
| Adjusted closing net assets (₹710.8m at closing rate) | £6,625,537.63 |
| Original post-acquisition profit translated | £389,640.03 |
| Journal adjustments translated at H2 average | (£85,349.72) |
| **Adjusted post-acquisition profit translated** | **£304,290.31** |

The ₹9.2m net expense adjustment reduces translated post-acquisition profit by £85,349.72.

### Translation reserve movement

| Component | GBP |
|---|---:|
| Net asset translation difference | (£108,544.12) |
| Goodwill translation movement | (£23,944.83) |
| **Total India translation difference** | **(£132,488.96)** |

With proportionate NCI, goodwill belongs entirely to the parent:

| Attribution | GBP |
|---|---:|
| Parent FCTR, including goodwill | (£110,780.13) |
| NCI FCTR | (£21,708.83) |
| **Total allocated** | **(£132,488.96)** |

The one-penny rounding adjustment is allocated to NCI so the displayed allocations reconcile exactly to the group total.

These are working calculations, not yet final approved consolidation postings. The journal approval caveat and blocked JE-016 must remain visible in the audit trail.

## Next step — inspect the existing acquisition module

Before adding FCTR functionality, let's check the current file so we don't overwrite or duplicate anything.

Run:

```powershell
Get-Content src\acquisition_accounting.py
```

Send me the output. We'll add the FCTR calculation using the existing functions and preserve the source data and audit trail.
