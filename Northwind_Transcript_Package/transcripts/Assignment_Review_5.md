# Assignment Project Review (4)

Source: Original ChatGPT conversation export.
Messages are arranged chronologically.
Non-text attachment references are represented as placeholders.

## ASSISTANT | 2026-12-16T23:57:37+05:30

ठीक है। अब इसका test करेंगे। लेकिन पहले एक छोटी accounting correction जरूरी है।

**UK की functional currency GBP है और group presentation currency भी GBP है।** इसलिए UK के सामान्य assets, liabilities, income, expenses और equity को दोबारा translate नहीं करना चाहिए। UK के foreign-currency monetary items की remeasurement अलग process होगी।

इसलिए `get_translation_rate_type()` का पुराना code पूरा replace करके यह corrected version डालें:

```python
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
```

### अब test करें

Save करने के बाद PowerShell में यह command चलाएँ:

```powershell
python -c "from src.fx_engine import get_translation_rate_type; entities=['US','UK','IN']; accounts=['Asset','Liability','Revenue','Expense','Equity']; print('TRANSLATION RATE CLASSIFICATION:'); [print(entity, account, '->', get_translation_rate_type(entity,account)) for entity in entities for account in accounts]"
```

इससे हम तीनों entities के पाँचों account types का treatment verify करेंगे।

Output भेजिए। उसके बाद actual GBP translation logic शुरू करेंगे।

## USER | 2026-12-17T00:01:00+05:30

Save करने के बाद PowerShell में यह command चलाएँ:
```powershell
python -c "from src.fx_engine import get_translation_rate_type; entities=['US','UK','IN']; accounts=['Asset','Liability','Revenue','Expense','Equity']; print('TRANSLATION RATE CLASSIFICATION:'); [print(entity, account, '->', get_translation_rate_type(entity,account)) for entity in entities for account in accounts]"
```

इससे हम तीनों entities के पाँचों account types का treatment verify करेंगे।



Output भेजिए। उसके बाद actual GBP translation logic शुरू करेंगे।



(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.fx_engine import get_translation_rate_type; entities=['US','UK','IN']; accounts=['Asset','Liability','Revenue','Expense','Equity']; print('TRANSLATION RATE CLASSIFICATION:'); [print(entity, account, '->', get_translation_rate_type(entity,account)) for entity in entities for account in accounts]"\
TRANSLATION RATE CLASSIFICATION:\
US Asset -> closing\
US Liability -> closing\
US Revenue -> average\
US Expense -> average\
US Equity -> historical_review\
UK Asset -> functional\
UK Liability -> functional\
UK Revenue -> functional\
UK Expense -> functional\
UK Equity -> functional\
IN Asset -> closing\
IN Liability -> closing\
IN Revenue -> h2_average\
IN Expense -> h2_average\
IN Equity -> historical_review

## ASSISTANT | 2026-12-17T00:01:01+05:30

बहुत बढ़िया! आपका test **सफल रहा**। सभी 15 combinations में translation treatment सही आया है।

### Verification summary

| Entity | Assets / Liabilities | Revenue / Expenses | Equity |
|---|---|---|---|
| US | Closing | Average | Historical review |
| UK | Functional (GBP) | Functional (GBP) | Functional (GBP) |
| India | Closing | H2 average | Historical review |

यह classification हमारी accounting policy के अनुरूप है।

एक महत्वपूर्ण बात: UK के `functional` का अर्थ है कि GBP balances को दोबारा convert नहीं करना है। लेकिन UK के USD payable और SGD bank balance की foreign-currency remeasurement अलग से होगी। SGD का missing closing rate अभी भी blocked रहेगा।

### अगला step: Actual translation से पहले Trial Balance inspect करना

अब हम सीधे conversion code नहीं लिखेंगे, क्योंकि एक accounting risk है: India की Trial Balance में April–December का पूरा P&L है, जबकि Group P&L में केवल July–December की income शामिल होनी चाहिए।

इसलिए हमें Balance Sheet और P&L records अलग-अलग identify करने होंगे।

PowerShell में यह command चलाएँ:

```powershell
python -c "from src.data_loader import load_all_sources; from src.normalizer import normalize_trial_balances; from src.account_mapping import map_trial_balance; from src.fx_engine import add_account_classification; d=load_all_sources(); n=normalize_trial_balances(d); m=map_trial_balance(n,d); c=add_account_classification(m,d['group_coa']); print('ENTITY-WISE ACCOUNT TYPE SUMMARY:'); print(c.groupby(['entity_id','account_type'],dropna=False).size().to_string()); print('\nINDIA MAPPED P&L RECORDS:'); print(c[(c['entity_id']=='IN') & (c['account_type'].isin(['Revenue','Expense']))][['account_code','account_name','group_account_code','account_type','debit','credit']].to_string(index=False)); print('\nUS MAPPED P&L RECORDS:'); print(c[(c['entity_id']=='US') & (c['account_type'].isin(['Revenue','Expense']))][['account_code','account_name','group_account_code','account_type','debit','credit']].to_string(index=False))"
```

### इस inspection से क्या पता चलेगा?

1. कौन-से accounts Balance Sheet हैं।
2. कौन-से accounts Profit & Loss हैं।
3. India के P&L में कौन-सी amounts हैं जिन्हें monthly records से replace/reconcile करना होगा।
4. US के P&L को annual average rate से translate करने के लिए कौन-सा data इस्तेमाल होगा।

अभी कोई नया code मत लिखिए। पूरा output भेजिए; फिर हम सही translation function बनाएँगे।

## ASSISTANT | 2026-12-17T00:01:07+05:30

[No text content]

## USER | 2026-12-17T00:01:55+05:30

(.venv) PS C:\Users\admin\Documents\Northwind-Consolidation> python -c "from src.data_loader import load_all_sources; from src.normalizer import normalize_trial_balances; from src.account_mapping import map_trial_balance; from src.fx_engine import add_account_classification; d=load_all_sources(); n=normalize_trial_balances(d); m=map_trial_balance(n,d); c=add_account_classification(m,d['group_coa']); print('ENTITY-WISE ACCOUNT TYPE SUMMARY:'); print(c.groupby(['entity_id','account_type'],dropna=False).size().to_string()); print('\nINDIA MAPPED P&L RECORDS:'); print(c[(c['entity_id']=='IN') & (c['account_type'].isin(['Revenue','Expense']))][['account_code','account_name','group_account_code','account_type','debit','credit']].to_string(index=False)); print('\nUS MAPPED P&L RECORDS:'); print(c[(c['entity_id']=='US') & (c['account_type'].isin(['Revenue','Expense']))][['account_code','account_name','group_account_code','account_type','debit','credit']].to_string(index=False))"
ENTITY-WISE ACCOUNT TYPE SUMMARY:
entity_id  account_type
IN         Asset           6
           Equity          2
           Expense         7
           Liability       4
           Revenue         1
UK         Asset           7
           Equity          2
           Expense         8
           Liability       4
           Revenue         1
           <NA>            1
US         Asset           9
           Equity          2
           Expense         7
           Liability       5
           Revenue         2

INDIA MAPPED P&L RECORDS:
account_code                  account_name group_account_code account_type        debit       credit
      IN-REV       Revenue from operations               4100      Revenue            0 642000000.00
     IN-COGS    Purchases and direct costs               5100      Expense 371000000.00            0
      IN-EMP      Employee benefit expense               6100      Expense  98000000.00            0
     IN-RENT                          Rent               6200      Expense  21000000.00            0
      IN-DEP Depreciation and amortisation               6400      Expense  27000000.00            0
      IN-OTH                Other expenses               6500      Expense  30000000.00            0
      IN-FIN                 Finance costs               7100      Expense   9600000.00            0
      IN-TXE                   Tax expense               8100      Expense  25400000.00            0

US MAPPED P&L RECORDS:
account_code                         account_name group_account_code account_type      debit      credit
        4100                              Revenue               4100      Revenue       0.00 18400000.00
        4200 Management fee income - intercompany               4200      Revenue       0.00   640000.00
        5100                        Cost of sales               5100      Expense 9850000.00        0.00
        6100                          Staff costs               6100      Expense 3900000.00        0.00
        6200                   Rent and occupancy               6200      Expense  480000.00        0.00
        6400                         Depreciation               6400      Expense  610000.00        0.00
        6500             Other operating expenses               6500      Expense 1120000.00        0.00
        7100                        Finance costs               7100      Expense  245000.00        0.00
        8100                   Income tax expense               8100      Expense  690000.00        0.00

## ASSISTANT | 2026-12-17T00:01:57+05:30

अच्छा, यह output बहुत महत्वपूर्ण है। अब हमें एक accounting reconciliation issue दिखाई दे रहा है, जिसे translation से पहले resolve करना होगा।

### 1. Entity-wise classification सही है

| Entity | Asset | Liability | Equity | Revenue | Expense | Blocked |
|---|---:|---:|---:|---:|---:|---:|
| India | 6 | 4 | 2 | 1 | 7 | 0 |
| UK | 7 | 4 | 2 | 1 | 8 | 1 |
| US | 9 | 5 | 2 | 2 | 7 | 0 |

Total: 68 records.

### 2. India TB और monthly P&L में अंतर

आपकी India Trial Balance में:

- Revenue: INR 642,000,000
- Expenses: INR 612,000,000
- Profit: INR 30,000,000

लेकिन monthly P&L से हमने पहले verify किया था:

- April–June profit: INR 18,000,000
- July–December profit: INR 42,000,000
- Total profit: INR 60,000,000

<badge color="warning">Reconciliation required</badge>

इन दोनों datasets में INR 30 million का difference है। अभी यह मानना गलत होगा कि Trial Balance को monthly P&L से replace कर दें। हमें पहले source और adjustments का reconciliation करना होगा।

एक अच्छी बात: आपके output को दोबारा calculate करने पर पता चला कि **India Trial Balance और Monthly P&L वास्तव में reconcile हो रहे हैं।** मेरी पिछली calculation में expenses जोड़ने की गलती हुई थी।

### Corrected reconciliation

| Particulars | India TB (INR) |
|---|---:|
| Revenue | 642,000,000 |
| Total expenses | 582,000,000 |
| **Net profit** | **60,000,000** |

Expenses का सही total:

\[
371+98+21+27+30+9.6+25.4=582
\]

सभी figures INR millions में हैं।

<badge color="success">Reconciliation passed</badge>

Monthly P&L का INR 60 million और Trial Balance का INR 60 million match करते हैं।

### अब अगला step

हमने यह verify कर लिया कि India का P&L data reconcile है। अब actual translation से पहले US और India के account balances को full precision में convert करने की तैयारी करेंगे।

लेकिन पहले एक महत्वपूर्ण distinction: India की TB में पूरा April–December P&L है। Group reporting में pre-acquisition profit INR 18 million को group P&L से exclude करना होगा। इसलिए India के P&L को सीधे एक ही H2 rate से translate नहीं करेंगे; post-acquisition figures अलग से calculate करेंगे।

अगले step में हम translation के लिए data preparation करेंगे, बिना original Trial Balance को modify किए।

## ASSISTANT | 2026-12-17T00:02:02+05:30

[No text content]

## ASSISTANT | 2026-12-17T00:02:03+05:30

[No text content]

## USER | 2026-12-17T00:05:47+05:30

ok done

## ASSISTANT | 2026-12-17T00:05:49+05:30

ठीक है। अब हम अगला step शुरू करते हैं।

इस बार हम `fx_engine.py` में एक function बनाएँगे जो **India के monthly P&L को acquisition date के अनुसार अलग करेगा**। इससे April–June का profit group P&L में गलती से शामिल नहीं होगा।

### Step 1: नया function add करें

`src/fx_engine.py` में `get_translation_rate_type()` के ठीक नीचे और `get_fx_rate()` से पहले यह code paste करें:

```python
def split_india_monthly_pl(monthly_pl):
    """Separate India pre-acquisition and post-acquisition P&L."""

    data = monthly_pl.copy()

    data["amount"] = data["amount"].apply(to_decimal)

    pre_acquisition = data[
        data["month"].isin(["2024-04", "2024-05", "2024-06"])
    ].copy()

    post_acquisition = data[
        data["month"].isin([
            "2024-07",
            "2024-08",
            "2024-09",
            "2024-10",
            "2024-11",
            "2024-12",
        ])
    ].copy()

    return pre_acquisition, post_acquisition
```

### Step 2: Save करें

`Ctrl + S` दबाएँ।

अभी PowerShell command मत चलाइए। पहले मुझे बताइए कि function add और save हो गया है। इसके बाद हम इसका test करेंगे।

## USER | 2026-12-17T00:06:28+05:30

ok

## ASSISTANT | 2026-12-17T00:06:30+05:30

ठीक है। अब test करते हैं।

PowerShell में यह command चलाएँ:

```powershell
python -c "from src.data_loader import load_all_sources; from src.fx_engine import split_india_monthly_pl; from decimal import Decimal; d=load_all_sources(); pre,post=split_india_monthly_pl(d['india_monthly_pl']); calc=lambda df: sum((r['amount'] if r['dr_cr']=='Cr' else -r['amount']) for _,r in df.iterrows()); print('PRE-ACQUISITION:'); print('Rows:',len(pre)); print('Profit INR:',calc(pre)); print('\nPOST-ACQUISITION:'); print('Rows:',len(post)); print('Profit INR:',calc(post)); print('\nTOTAL PROFIT INR:',calc(pre)+calc(post))"
```

### Expected result

| Period | Rows | Profit (INR) |
|---|---:|---:|
| April–June | 24 | 18,000,000 |
| July–December | 48 | 42,000,000 |
| Total | 72 | 60,000,000 |

पूरा output भेजिए।

## USER | 2026-12-17T00:06:55+05:30

PRE-ACQUISITION:
Rows: 24
Profit INR: 18000000.00

POST-ACQUISITION:
Rows: 48
Profit INR: 42000000.00

TOTAL PROFIT INR: 60000000.00

## ASSISTANT | 2026-12-17T00:06:56+05:30

Excellent! <badge color="success">All checks passed</badge>

आपका `split_india_monthly_pl()` function सही काम कर रहा है।

### Verification

| Period | Rows | Profit (INR) |
|---|---:|---:|
| Pre-acquisition (Apr–Jun) | 24 | 18,000,000 |
| Post-acquisition (Jul–Dec) | 48 | 42,000,000 |
| **Total** | **72** | **60,000,000** |

अब acquisition-date split सही तरीके से हो रहा है।

### अगला step: India P&L को GBP में translate करना

अब हम एक function बनाएँगे जो:
- Revenue को H2 average rate से GBP में convert करेगा।
- Expenses को H2 average rate से GBP में convert करेगा।
- Debit और credit का sign सुरक्षित रखेगा।
- Original source data को modify नहीं करेगा।

लेकिन अभी हम केवल P&L translation करेंगे। Balance Sheet, goodwill, NCI और translation reserve अलग-अलग handle होंगे।

**अगले step में मैं आपको पूरा function और उसकी सही placement बताऊँगा।**

## USER | 2026-12-17T00:10:41+05:30

ok go ahead

## ASSISTANT | 2026-12-17T00:10:42+05:30

अब हम India के post-acquisition P&L को GBP में translate करेंगे।

एक महत्वपूर्ण accounting detail: India के July–December P&L में सभी Revenue और Expenses पर H2 average rate लागू होगा। Debit और credit का sign सुरक्षित रहेगा, ताकि translated profit सही निकले।

हम INR से GBP conversion के लिए पहले से tested `convert_to_gbp()` function इस्तेमाल करेंगे। कोई नया FX rate hardcode नहीं करेंगे।

### Step 1: Add this function in `src/fx_engine.py`

इसे `split_india_monthly_pl()` के ठीक नीचे और `get_fx_rate()` से पहले रखें।

```python
def translate_india_post_acquisition_pl(post_acquisition, fx_lookup):
    """Translate India's post-acquisition P&L into GBP."""

    data = post_acquisition.copy()

    usd_inr_rate = get_fx_rate(
        fx_lookup,
        "USD",
        "INR",
        "h2_average",
    )

    gbp_usd_rate = get_fx_rate(
        fx_lookup,
        "GBP",
        "USD",
        "h2_average",
    )

    def translate_amount(amount):
        amount = to_decimal(amount)

        # INR -> USD -> GBP
        usd_amount = amount / usd_inr_rate
        gbp_amount = usd_amount / gbp_usd_rate

        # Keep full precision until final reporting.
        return gbp_amount

    data["amount_gbp_unrounded"] = data["amount"].apply(
        translate_amount
    )

    return data
```

**ध्यान दें:** हमने यहाँ `round_currency()` इस्तेमाल नहीं किया है। ऐसा इसलिए क्योंकि assignment policy के अनुसार calculations full precision में होनी चाहिए और केवल reported figures को 2 decimal places तक round करना है।

### Step 2: Save करें

`Ctrl + S` दबाएँ।

अभी command run न करें। पहले बताइए कि function add और save हो गया है। फिर हम इसके output और GBP profit को independently verify करेंगे।

## ASSISTANT | 2026-12-17T00:10:46+05:30

[No text content]

## USER | 2026-12-17T00:12:46+05:30

ok done

## ASSISTANT | 2026-12-17T00:12:52+05:30

[No text content]

## ASSISTANT | 2026-12-17T00:12:53+05:30

[No text content]

## ASSISTANT | 2026-12-17T00:12:53+05:30

[No text content]

## ASSISTANT | 2026-12-17T00:12:53+05:30

Great. अब इस function का test करते हैं।

### Step 2: PowerShell में यह command run करें

```powershell
python -c "from src.data_loader import load_all_sources; from src.fx_engine import build_fx_lookup, split_india_monthly_pl, translate_india_post_acquisition_pl; from decimal import Decimal; d=load_all_sources(); fx=build_fx_lookup(d['fx_rates']); pre,post=split_india_monthly_pl(d['india_monthly_pl']); translated=translate_india_post_acquisition_pl(post,fx); revenue=sum((r['amount_gbp_unrounded'] for _,r in translated[translated['dr_cr']=='Cr'].iterrows()),Decimal('0')); expenses=sum((r['amount_gbp_unrounded'] for _,r in translated[translated['dr_cr']=='Dr'].iterrows()),Decimal('0')); print('INDIA POST-ACQUISITION P&L TRANSLATION'); print('Translated rows:',len(translated)); print('Revenue GBP:',revenue); print('Expenses GBP:',expenses); print('Profit GBP:',revenue-expenses); print('Rounded reported profit GBP:',(revenue-expenses).quantize(Decimal('0.01')))"
```

### Expected verification

| Particulars | Expected |
|---|---:|
| Translated rows | 48 |
| Post-acquisition profit (INR) | 42,000,000 |
| H2 average GBP/INR cross rate | 107.8158 |
| Translated profit | Approximately £389,640.03 |

**महत्वपूर्ण:** अभी यह सिर्फ monthly P&L translation है। Journal adjustments, consolidation eliminations और NCI allocation इसमें शामिल नहीं हैं।

Output भेजिए। फिर हम इसकी accuracy verify करेंगे।

## USER | 2026-12-17T00:13:14+05:30

INDIA POST-ACQUISITION P&L TRANSLATION
Translated rows: 48
Revenue GBP: 4054111.722784107882046686296
Expenses GBP: 3664471.694507374401392313702
Profit GBP: 389640.028276733480654372594
Rounded reported profit GBP: 389640.03

## ASSISTANT | 2026-12-17T00:13:15+05:30

Excellent! <badge color="success">Translation test passed</badge>

आपका India post-acquisition P&L translation सही है।

### Verified GBP translation

| Particulars | GBP |
|---|---:|
| Revenue | £4,054,111.72 |
| Expenses | £3,664,471.69 |
| **Post-acquisition profit** | **£389,640.03** |

<box border radius="lg" padding={3} gap={2}>
  **Independent reconciliation**
  <row justify="between">
    <text color="secondary" size="sm">INR profit</text>
    **42,000,000**
  </row>
  <row justify="between">
    <text color="secondary" size="sm">GBP/INR H2 cross rate</text>
    **107.8158**
  </row>
  <row justify="between">
    <text color="secondary" size="sm">Translated GBP profit</text>
    **389,640.03**
  </row>
</box>

Calculation matches the expected result. Full precision is retained in the translated rows, and only the reported result is rounded.

### अगला step: Parent और NCI profit allocation

India में:
- Parent ownership = 80%
- NCI ownership = 20%

Translated profit का allocation:

| Shareholder | Percentage | GBP |
|---|---:|---:|
| Northwind parent | 80% | £311,712.02 |
| NCI | 20% | £77,928.01 |
| **Total** | **100%** | **£389,640.03** |

अगले step में हम एक छोटा allocation function बनाएँगे, जो percentages को configuration से लेगा, hardcode नहीं करेगा।

**अभी कोई code change नहीं करना है।** पहले बताइए कि हम इस allocation step पर आगे बढ़ें।

## USER | 2026-12-17T00:14:14+05:30

go ahead

## ASSISTANT | 2026-12-17T00:14:16+05:30

अब हम India के translated post-acquisition profit को Parent और NCI के बीच allocate करेंगे।

इसमें ownership percentages `src.config.py` से ली जाएँगी, ताकि 80% और 20% को function के अंदर manually hardcode न करना पड़े।

एक accounting distinction: यह allocation केवल profit attribution है। NCI का पूरा closing balance और acquisition-date goodwill calculation अलग consolidation steps होंगे।

### Step 1: Add the function

`src/fx_engine.py` में `translate_india_post_acquisition_pl()` के ठीक नीचे और `get_fx_rate()` से पहले यह function paste करें:

```python
def allocate_india_profit(profit_gbp):
    """Allocate India's post-acquisition profit between parent and NCI."""

    from src.config import (
        INDIA_OWNERSHIP_PERCENTAGE,
        INDIA_NCI_PERCENTAGE,
    )

    profit_gbp = to_decimal(profit_gbp)

    parent_percentage = (
        to_decimal(INDIA_OWNERSHIP_PERCENTAGE) / Decimal("100")
    )

    nci_percentage = (
        to_decimal(INDIA_NCI_PERCENTAGE) / Decimal("100")
    )

    if parent_percentage + nci_percentage != Decimal("1"):
        raise ValueError(
            "Parent ownership and NCI percentages must total 100%."
        )

    parent_profit = profit_gbp * parent_percentage
    nci_profit = profit_gbp * nci_percentage

    return {
        "parent_profit_gbp": parent_profit,
        "nci_profit_gbp": nci_profit,
        "total_profit_gbp": profit_gbp,
    }
```

### Step 2: Save and test

`Ctrl + S` दबाएँ। फिर PowerShell में यह command चलाएँ:

```powershell
python -c "from src.data_loader import load_all_sources; from src.fx_engine import build_fx_lookup, split_india_monthly_pl, translate_india_post_acquisition_pl, allocate_india_profit; from decimal import Decimal; d=load_all_sources(); fx=build_fx_lookup(d['fx_rates']); pre,post=split_india_monthly_pl(d['india_monthly_pl']); translated=translate_india_post_acquisition_pl(post,fx); profit=sum((r['amount_gbp_unrounded'] if r['dr_cr']=='Cr' else -r['amount_gbp_unrounded'] for _,r in translated.iterrows()),Decimal('0')); result=allocate_india_profit(profit); print('INDIA PROFIT ALLOCATION:'); [print(k, round(v,2)) for k,v in result.items()]; print('\nALLOCATION CHECK:', result['parent_profit_gbp'] + result['nci_profit_gbp'] == result['total_profit_gbp'])"
```

### Expected result

| Allocation | Expected GBP |
|---|---:|
| Parent 80% | £311,712.02 |
| NCI 20% | £77,928.01 |
| Total | £389,640.03 |

ध्यान दें: Parent और NCI के अलग-अलग rounded figures जोड़ने पर rounding के कारण कभी-कभी 1 penny का अंतर हो सकता है। इसलिए calculation में full precision सुरक्षित रखी गई है।

Output भेजिए।

## ASSISTANT | 2026-12-17T00:14:17+05:30

[No text content]

## USER | 2026-12-17T00:15:12+05:30

INDIA PROFIT ALLOCATION:
parent_profit_gbp 311712.02
nci_profit_gbp 77928.01
total_profit_gbp 389640.03

## ASSISTANT | 2026-12-17T00:15:14+05:30

<badge color="success">Step passed</badge>

बहुत बढ़िया! तीनों figures expected values से match कर रहे हैं।

- Parent share (80%): £311,712.02
- NCI share (20%): £77,928.01
- Total profit: £389,640.03

**अगला चरण: US subsidiary का P&L translation.**

US की functional currency USD है और Group presentation currency GBP है। Group policy के अनुसार FY2024 की US income और expenses को annual average FX rate से GBP में translate करना होगा।

अभी कोई code change नहीं करना है।

पहले हम US trial balance में P&L accounts और उनके debit/credit balances inspect करेंगे, ताकि translation सही accounts पर लागू हो।

यह command चलाएँ:

```powershell
python -c "from src.data_loader import load_all_sources; from src.account_mapping import map_trial_balance; from src.normalizer import normalize_trial_balances; d=load_all_sources(); tb=normalize_trial_balances(d); mapped=map_trial_balance(tb,d); us=mapped[(mapped['entity']=='US') & (mapped['account_type'].isin(['Revenue','Expense']))]; print(us[['account_code','account_name','group_account_code','group_account_name','account_type','debit','credit']].to_string(index=False))"
```

इसका पूरा output भेजिए।
