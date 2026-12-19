
"""Group consolidation engine for Northwind FY2024."""

from decimal import Decimal
import json
import pandas as pd
from src.intercompany_reconciliation import reconcile_intercompany

from src.config import PRESENTATION_CURRENCY
from src.fx_engine import get_fx_rate, to_decimal

from src.acquisition_accounting import (
    calculate_acquisition_consideration,
    calculate_acquisition_net_assets,
    calculate_goodwill,
    get_acquisition_fx_rates,
)
from src.fx_engine import round_currency


def convert_to_gbp_unrounded(
    amount,
    currency,
    rate_type,
    fx_lookup,
):
    """Convert an amount to GBP without rounding intermediate results.

    FX convention:
    quote currency units per one base currency unit.

    Rounding is deliberately deferred to the reporting/posting stage.
    """

    amount = to_decimal(amount)

    if currency == PRESENTATION_CURRENCY:
        return amount

    if currency == "USD":
        gbp_usd_rate = get_fx_rate(
            fx_lookup,
            "GBP",
            "USD",
            rate_type,
        )
        return amount / gbp_usd_rate

    if currency == "INR":
        usd_inr_rate = get_fx_rate(
            fx_lookup,
            "USD",
            "INR",
            rate_type,
        )
        gbp_usd_rate = get_fx_rate(
            fx_lookup,
            "GBP",
            "USD",
            rate_type,
        )
        return amount / usd_inr_rate / gbp_usd_rate

    if currency == "SGD":
        raise ValueError(
            "MISSING_FX_RATE: GBP/SGD conversion is blocked "
            "because the FY2024 closing rate is unavailable."
        )

    raise ValueError(
        f"Unsupported currency for GBP conversion: {currency}"
    )


from src.fx_engine import get_translation_rate_type


def translate_entity_trial_balance(adjusted_tb, fx_lookup):
    """Translate supported entity balances into GBP at full precision.

    Equity rows are held for historical-rate review.
    Blocked mappings and unsupported rates are retained as exceptions.
    The input DataFrame is never modified.
    """

    translated = adjusted_tb.copy()

    translated["debit_gbp_unrounded"] = None
    translated["credit_gbp_unrounded"] = None
    translated["translation_status"] = None
    translated["translation_exception"] = None

    for index, row in translated.iterrows():
        if row["mapping_status"] != "MAPPED":
            translated.at[index, "translation_status"] = "BLOCKED_MAPPING"
            translated.at[index, "translation_exception"] = (
                row["mapping_issue"] or "Account mapping requires review."
            )
            continue

        entity = str(row["entity_id"])
        account_type = str(row["account_type"])
        currency = str(row["functional_currency"])

        rate_type = get_translation_rate_type(entity, account_type)

        if rate_type == "historical_review":
            translated.at[index, "translation_status"] = "HISTORICAL_RATE_REVIEW"
            translated.at[index, "translation_exception"] = (
                "Historical equity rate requires supporting evidence."
            )
            continue

        if rate_type == "blocked":
            translated.at[index, "translation_status"] = "BLOCKED_FX"
            translated.at[index, "translation_exception"] = (
                f"No valid translation policy for entity {entity} "
                f"and account type {account_type}."
            )
            continue

        try:
            debit_gbp = convert_to_gbp_unrounded(
                row["debit"],
                currency,
                rate_type,
                fx_lookup,
            )
            credit_gbp = convert_to_gbp_unrounded(
                row["credit"],
                currency,
                rate_type,
                fx_lookup,
            )

            translated.at[index, "debit_gbp_unrounded"] = debit_gbp
            translated.at[index, "credit_gbp_unrounded"] = credit_gbp
            translated.at[index, "translation_status"] = "TRANSLATED"

        except (ValueError, TypeError) as exc:
            translated.at[index, "translation_status"] = "BLOCKED_FX"
            translated.at[index, "translation_exception"] = str(exc)

    return translated


def build_translation_reconciliation(translated_tb):
    """Reconcile translated rows and separately report excluded balances.

    Amounts are presented in GBP only for successfully translated rows.
    Excluded source balances remain in their original functional currencies.
    """

    results = []

    for entity, entity_rows in translated_tb.groupby("entity_id"):
        translated = entity_rows[
            entity_rows["translation_status"] == "TRANSLATED"
        ]

        historical = entity_rows[
            entity_rows["translation_status"] == "HISTORICAL_RATE_REVIEW"
        ]

        blocked_mapping = entity_rows[
            entity_rows["translation_status"] == "BLOCKED_MAPPING"
        ]

        blocked_fx = entity_rows[
            entity_rows["translation_status"] == "BLOCKED_FX"
        ]

        debit_gbp = sum(
            (to_decimal(value) for value in translated["debit_gbp_unrounded"]),
            Decimal("0"),
        )

        credit_gbp = sum(
            (to_decimal(value) for value in translated["credit_gbp_unrounded"]),
            Decimal("0"),
        )

        historical_debit = sum(
            (to_decimal(value) for value in historical["debit"]),
            Decimal("0"),
        )

        historical_credit = sum(
            (to_decimal(value) for value in historical["credit"]),
            Decimal("0"),
        )

        blocked_mapping_debit = sum(
            (to_decimal(value) for value in blocked_mapping["debit"]),
            Decimal("0"),
        )

        blocked_mapping_credit = sum(
            (to_decimal(value) for value in blocked_mapping["credit"]),
            Decimal("0"),
        )

        blocked_fx_debit = sum(
            (to_decimal(value) for value in blocked_fx["debit"]),
            Decimal("0"),
        )

        blocked_fx_credit = sum(
            (to_decimal(value) for value in blocked_fx["credit"]),
            Decimal("0"),
        )

        results.append({
            "entity_id": entity,
            "translated_rows": len(translated),
            "historical_review_rows": len(historical),
            "blocked_mapping_rows": len(blocked_mapping),
            "blocked_fx_rows": len(blocked_fx),
            "translated_debit_gbp": debit_gbp,
            "translated_credit_gbp": credit_gbp,
            "translated_difference_gbp": credit_gbp - debit_gbp,
            "historical_equity_source_debit": historical_debit,
            "historical_equity_source_credit": historical_credit,
            "blocked_mapping_source_debit": blocked_mapping_debit,
            "blocked_mapping_source_credit": blocked_mapping_credit,
            "blocked_fx_source_debit": blocked_fx_debit,
            "blocked_fx_source_credit": blocked_fx_credit,
            "reconciliation_status": (
                "EXCEPTIONS_REPORTED"
                if len(historical) + len(blocked_mapping) + len(blocked_fx) > 0
                else "REVIEW_REQUIRED"
            ),
        })

    return pd.DataFrame(results)

def build_intercompany_pnl_elimination(data, fx_lookup):
    """Build a proposed US-UK management-fee P&L elimination."""

    reconciliation = reconcile_intercompany(data)

    matched_refs = reconciliation.loc[
        reconciliation["status"] == "MATCHED",
        "doc_ref",
    ].tolist()

    if not matched_refs:
        raise ValueError("No matched intercompany invoices to eliminate.")

    ic = data["intercompany"]

    us = ic[
        (ic["reporting_entity"] == "US")
        & (ic["counterparty"] == "UK")
        & (ic["doc_ref"].isin(matched_refs))
    ]

    uk = ic[
        (ic["reporting_entity"] == "UK")
        & (ic["counterparty"] == "US")
        & (ic["doc_ref"].isin(matched_refs))
    ]

    if set(us["doc_ref"]) != set(uk["doc_ref"]):
        raise ValueError("Matched invoice references do not agree.")

    eliminated_source_rows = []

    for reference in matched_refs:
        us_row = us[us["doc_ref"] == reference].iloc[0]
        uk_row = uk[uk["doc_ref"] == reference].iloc[0]

        eliminated_source_rows.append(
            f"intercompany.csv:{us_row.name + 2}"
        )
        eliminated_source_rows.append(
            f"intercompany.csv:{uk_row.name + 2}"
        )

    eliminated_source_rows_text = "; ".join(
        eliminated_source_rows
    )

    usd_total = Decimal("0")
    uk_expense_gbp = Decimal("0")

    for reference in matched_refs:
        us_row = us[us["doc_ref"] == reference].iloc[0]
        uk_row = uk[uk["doc_ref"] == reference].iloc[0]

        if (
            str(us_row["doc_currency"]) != "USD"
            or str(uk_row["doc_currency"]) != "USD"
            or str(uk_row["booked_currency"]) != "GBP"
        ):
            raise ValueError(
                f"Unexpected currency convention for {reference}."
            )

        us_amount = to_decimal(us_row["doc_amount"])
        uk_amount = to_decimal(uk_row["doc_amount"])

        if us_amount != uk_amount:
            raise ValueError(
                f"Invoice amount mismatch: {reference}"
            )

        usd_total += us_amount
        uk_expense_gbp += to_decimal(uk_row["booked_amount"])

    average_rate = get_fx_rate(
        fx_lookup, "GBP", "USD", "average"
    )

    us_income_gbp = usd_total / average_rate
    residual_gbp = us_income_gbp - uk_expense_gbp

    group_coa = {
        str(row["account_code"]): row["account_name"]
        for _, row in data["group_coa"].iterrows()
    }

    journal_id = "CON-IC-PNL-001"

    postings = [
        ("4200", us_income_gbp, Decimal("0")),
        ("6300", Decimal("0"), uk_expense_gbp),
    ]

    if residual_gbp >= 0:
        postings.append(("7300", Decimal("0"), residual_gbp))
    else:
        postings.append(("7300", abs(residual_gbp), Decimal("0")))

    rows = []

    for line_number, (account, debit, credit) in enumerate(
        postings, start=1
    ):
        rows.append({
            "entity_id": "GROUP",
            "account_code": account,
            "account_name": group_coa[account],
            "cost_centre": "",
            "period": "FY2024",
            "functional_currency": "GBP",
            "transaction_currency": "GBP",
            "transaction_amount": None,
            "debit": debit,
            "credit": credit,
            "source_file": "intercompany.csv",
            "source_row": f"{journal_id}-L{line_number}",
            "eliminates_source_rows": eliminated_source_rows_text,
            "group_account_code": account,
            "group_account_name": group_coa[account],
            "mapping_status": "MAPPED",
            "mapping_issue": "",
            "journal_id": journal_id,
            "journal_date": "2024-12-31",
            "journal_description": (
                "Proposed elimination of matched US-UK "
                "management fees"
            ),
            "prepared_by": "Consolidation engine - proposed",
            "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
        })

    return {
        "journal_rows": pd.DataFrame(rows),
        "matched_references": matched_refs,
        "unmatched_exceptions": reconciliation[
            reconciliation["status"] != "MATCHED"
        ].copy(),
        "us_income_gbp": us_income_gbp,
        "uk_expense_gbp": uk_expense_gbp,
        "residual_fx_gbp": residual_gbp,
        "matched_usd": usd_total,
    }

def build_uk_payable_remeasurement_journal(adjusted_tb, fx_lookup):
    """Build a proposed UK foreign-currency payable remeasurement journal."""

    from src.fx_engine import remeasure_uk_foreign_currency, round_currency

    report = remeasure_uk_foreign_currency(adjusted_tb, fx_lookup)

    payable = report[
        (report["entity_id"] == "UK")
        & (report["account_code"] == "2150")
        & (report["status"] == "REVIEW_REQUIRED")
    ]

    if len(payable) != 1:
        raise ValueError(
            "Expected exactly one review-required UK intercompany payable."
        )

    fx_loss = round_currency(
        abs(to_decimal(payable.iloc[0]["fx_gain_loss"]))
    )

    if fx_loss == 0:
        raise ValueError("No payable remeasurement adjustment is required.")

    journal_id = "UK-FX-REMEAS-001"

    rows = [
        {
            "entity_id": "UK",
            "account_code": "7300",
            "account_name": "Foreign exchange gains and losses",
            "cost_centre": "",
            "period": "FY2024",
            "functional_currency": "GBP",
            "transaction_currency": "GBP",
            "transaction_amount": None,
            "debit": fx_loss,
            "credit": Decimal("0"),
            "source_file": "tb_uk.csv",
            "source_row": f"{journal_id}-L1",
            "adjusts_source_rows": "tb_uk.csv:10",
            "group_account_code": "7300",
            "group_account_name": "Foreign exchange gains and losses",
            "mapping_status": "MAPPED",
            "mapping_issue": "",
            "journal_id": journal_id,
            "journal_date": "2024-12-31",
            "journal_description": "Proposed closing-rate remeasurement of USD intercompany payable",
            "prepared_by": "Consolidation engine - proposed",
            "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
        },
        {
            "entity_id": "UK",
            "account_code": "2150",
            "account_name": "Due to Northwind Inc",
            "cost_centre": "",
            "period": "FY2024",
            "functional_currency": "GBP",
            "transaction_currency": "GBP",
            "transaction_amount": None,
            "debit": Decimal("0"),
            "credit": fx_loss,
            "source_file": "tb_uk.csv",
            "source_row": f"{journal_id}-L2",
            "adjusts_source_rows": "tb_uk.csv:10",
            "group_account_code": "2150",
            "group_account_name": "Intercompany payables",
            "mapping_status": "MAPPED",
            "mapping_issue": "",
            "journal_id": journal_id,
            "journal_date": "2024-12-31",
            "journal_description": "Proposed closing-rate remeasurement of USD intercompany payable",
            "prepared_by": "Consolidation engine - proposed",
            "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
        },
    ]

    return {
        "journal_rows": pd.DataFrame(rows),
        "remeasurement_report": payable.copy(),
        "fx_loss_gbp": fx_loss,
        "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
    }

def build_india_acquisition_elimination(fx_lookup):
    """Build proposed elimination of the parent's India investment
    against acquisition-date equity, goodwill and NCI.
    """

    consideration = calculate_acquisition_consideration(fx_lookup)
    net_assets = calculate_acquisition_net_assets()
    goodwill = calculate_goodwill(fx_lookup)
    rates = get_acquisition_fx_rates(fx_lookup)

    gbp_inr_rate = rates["gbp_inr_spot"]

    share_capital_gbp = round_currency(
        Decimal("250000000") / gbp_inr_rate
    )

    pre_acquisition_reserves_gbp = round_currency(
        Decimal("428000000") / gbp_inr_rate
    )

    goodwill_gbp = goodwill["goodwill_gbp_at_acquisition"]
    investment_gbp = consideration["consideration_gbp"]

    nci_gbp = round_currency(
        net_assets["nci_net_assets_inr"] / gbp_inr_rate
    )

    postings = [
        ("3100", share_capital_gbp, Decimal("0")),
        ("3200", pre_acquisition_reserves_gbp, Decimal("0")),
        ("1700", goodwill_gbp, Decimal("0")),
        ("1610", Decimal("0"), investment_gbp),
        ("3400", Decimal("0"), nci_gbp),
    ]

    debit_total = sum(
        (debit for _, debit, _ in postings),
        Decimal("0"),
    )
    credit_total = sum(
        (credit for _, _, credit in postings),
        Decimal("0"),
    )

    if debit_total != credit_total:
        raise ValueError(
            f"Acquisition elimination is unbalanced: "
            f"debit={debit_total}, credit={credit_total}"
        )

    account_names = {
        "3100": "Share capital",
        "3200": "Retained earnings",
        "1700": "Goodwill",
        "1610": "Investment in subsidiaries - India",
        "3400": "Non-controlling interest",
    }

    journal_id = "CON-IND-ACQ-001"
    source_rows_by_account = {
        "3100": "acquisition_note.md:11",
        "3200": "acquisition_note.md:12; acquisition_note.md:13",
        "1700": (
            "acquisition_note.md:4; acquisition_note.md:5; "
            "acquisition_note.md:11; acquisition_note.md:12; "
            "acquisition_note.md:13; acquisition_note.md:14"
        ),
        "1610": "acquisition_note.md:5",
        "3400": (
            "acquisition_note.md:4; acquisition_note.md:11; "
            "acquisition_note.md:12; acquisition_note.md:13; "
            "acquisition_note.md:14"
        ),
    }

    rows = []

    for line_number, (account, debit, credit) in enumerate(
        postings, start=1
    ):
        rows.append({
            "entity_id": "GROUP",
            "account_code": account,
            "account_name": account_names[account],
            "cost_centre": "",
            "period": "FY2024",
            "functional_currency": "GBP",
            "transaction_currency": "GBP",
            "transaction_amount": None,
            "debit": debit,
            "credit": credit,
            "source_file": "acquisition_note.md",
            "source_row": f"{journal_id}-L{line_number}",
            "eliminates_source_rows": source_rows_by_account[account],
            "group_account_code": account,
            "group_account_name": account_names[account],
            "mapping_status": "MAPPED",
            "mapping_issue": "",
            "journal_id": journal_id,
            "journal_date": "2024-07-01",
            "journal_description": (
                "Proposed elimination of India investment "
                "against acquisition-date equity, goodwill and NCI"
            ),
            "prepared_by": "Consolidation engine - proposed",
            "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
        })

    return {
        "journal_rows": pd.DataFrame(rows),
        "debit_total": debit_total,
        "credit_total": credit_total,
        "goodwill_gbp": goodwill_gbp,
        "nci_gbp": nci_gbp,
        "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
    }



def build_intercompany_balance_elimination(
    data,
    translated_tb,
    fx_lookup,
):
    """Build a proposed elimination for matched US-UK IC balances.

    Only invoice references matched in both entity registers
    are included. The unmatched invoice is retained as an exception.

    This function does not approve or post the journal.
    """

    reconciliation = reconcile_intercompany(data)

    matched = reconciliation[
        reconciliation["status"] == "MATCHED"
    ].copy()

    unmatched = reconciliation[
        reconciliation["status"] != "MATCHED"
    ].copy()

    if matched.empty:
        raise ValueError(
            "No matched intercompany invoices are available."
        )

    matched_usd = sum(
        (to_decimal(value) for value in matched["us_doc_amount"]),
        Decimal("0"),
    )

    matched_uk_usd = sum(
        (to_decimal(value) for value in matched["uk_doc_amount"]),
        Decimal("0"),
    )

    if matched_usd != matched_uk_usd:
        raise ValueError(
            "Matched US and UK invoice totals do not agree."
        )

    closing_rate = get_fx_rate(
        fx_lookup,
        "GBP",
        "USD",
        "closing",
    )

    matched_gbp = matched_usd / closing_rate

    required_columns = {
        "entity_id",
        "group_account_code",
        "debit_gbp_unrounded",
        "credit_gbp_unrounded",
        "translation_status",
    }

    missing = required_columns - set(translated_tb.columns)
    if missing:
        raise ValueError(
            f"Translated TB is missing columns: {sorted(missing)}"
        )

    us_rows = translated_tb[
        (translated_tb["entity_id"] == "US")
        & (translated_tb["group_account_code"] == "1250")
    ]

    uk_rows = translated_tb[
        (translated_tb["entity_id"] == "UK")
        & (translated_tb["group_account_code"] == "2150")
    ]

    if len(us_rows) != 1 or len(uk_rows) != 1:
        raise ValueError(
            "Expected exactly one US 1250 receivable row "
            "and one UK 2150 payable row."
        )

    if (
        us_rows.iloc[0]["translation_status"] != "TRANSLATED"
        or uk_rows.iloc[0]["translation_status"] != "TRANSLATED"
    ):
        raise ValueError(
            "Intercompany balances must be translated successfully."
        )

    us_receivable = (
        to_decimal(us_rows.iloc[0]["debit_gbp_unrounded"])
        - to_decimal(us_rows.iloc[0]["credit_gbp_unrounded"])
    )

    uk_payable = (
        to_decimal(uk_rows.iloc[0]["credit_gbp_unrounded"])
        - to_decimal(uk_rows.iloc[0]["debit_gbp_unrounded"])
    )

    if us_receivable < matched_gbp:
        raise ValueError(
            "US receivable is lower than the matched invoice balance."
        )


    # Verify the original UK payable against the matched
    # invoice register before calculating remeasurement.
    uk_ic_records = data["intercompany"]

    uk_matched_records = uk_ic_records[
        (uk_ic_records["reporting_entity"] == "UK")
        & (uk_ic_records["doc_ref"].isin(
            matched["doc_ref"].tolist()
        ))
    ]

    uk_booked_gbp = sum(
        (
            to_decimal(value)
            for value in uk_matched_records["booked_amount"]
        ),
        Decimal("0"),
    )

    if uk_payable != uk_booked_gbp:
        raise ValueError(
            "Translated UK payable does not agree with "
            "the matched UK invoice book values."
        )

    # Separate proposed adjustment required before elimination.
    uk_remeasurement_gbp = matched_gbp - uk_payable

    if uk_remeasurement_gbp < 0:
        raise ValueError(
            "Unexpected negative UK payable remeasurement."
        )


    amount = round_currency(matched_gbp)

    journal_id = "CON-IC-BAL-001"
    eliminated_source_rows_text = (
        f"{us_rows.iloc[0]['source_file']}:"
        f"{us_rows.iloc[0]['source_row']}; "
        f"{uk_rows.iloc[0]['source_file']}:"
        f"{uk_rows.iloc[0]['source_row']}"
    )

    rows = [
        {
            "entity_id": "GROUP",
            "account_code": "2150",
            "account_name": "Intercompany payables",
            "group_account_code": "2150",
            "group_account_name": "Intercompany payables",
            "debit": amount,
            "credit": Decimal("0"),
            "functional_currency": "GBP",
            "transaction_currency": "GBP",
            "period": "FY2024",
            "source_file": "intercompany.csv",
            "source_row": journal_id + "-L1",
            "eliminates_source_rows": eliminated_source_rows_text,
            "journal_id": journal_id,
            "journal_date": "2024-12-31",
            "journal_description": "Proposed elimination of matched US-UK intercompany payable",
            "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
        },
        {
            "entity_id": "GROUP",
            "account_code": "1250",
            "account_name": "Intercompany receivables",
            "group_account_code": "1250",
            "group_account_name": "Intercompany receivables",
            "debit": Decimal("0"),
            "credit": amount,
            "functional_currency": "GBP",
            "transaction_currency": "GBP",
            "period": "FY2024",
            "source_file": "intercompany.csv",
            "source_row": journal_id + "-L2",
            "eliminates_source_rows": eliminated_source_rows_text,
            "journal_id": journal_id,
            "journal_date": "2024-12-31",
            "journal_description": "Proposed elimination of matched US-UK intercompany receivable",
            "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
        },
    ]

    return {
        "journal_rows": pd.DataFrame(rows),
        "matched_references": matched["doc_ref"].tolist(),
        "matched_usd": matched_usd,
        "matched_gbp_unrounded": matched_gbp,
        "us_receivable_gbp": us_receivable,
        "uk_payable_gbp": uk_payable,
        "uk_remeasurement_gbp": uk_remeasurement_gbp,
        "unmatched_exceptions": unmatched,
        "unmatched_usd": sum(
            (
                to_decimal(value)
                for value in unmatched["us_doc_amount"]
                if value is not None
            ),
            Decimal("0"),
        ),
        "debit_total": amount,
        "credit_total": amount,
        "approval_status": "REVIEW_REQUIRED_NOT_POSTED",
    }

def build_consolidated_trial_balance(translated_tb):
    """Aggregate successfully translated entity balances by group account.

    Translation exceptions remain separate.
    Proposed consolidation journals are deliberately excluded.

    This is a draft translated group TB, not a finalized
    or approved consolidated trial balance.
    """

    required_columns = {
        "entity_id",
        "group_account_code",
        "group_account_name",
        "account_type",
        "debit_gbp_unrounded",
        "credit_gbp_unrounded",
        "translation_status",
        "translation_exception",
    }

    missing = required_columns - set(translated_tb.columns)

    if missing:
        raise ValueError(
            f"Translated TB is missing columns: {sorted(missing)}"
        )

    # Include only rows that have been successfully translated.
    translated = translated_tb[
        translated_tb["translation_status"] == "TRANSLATED"
    ].copy()

    # Preserve all rows requiring historical-rate, mapping,
    # or FX review separately.
    exceptions = translated_tb[
        translated_tb["translation_status"] != "TRANSLATED"
    ].copy()

    if translated["group_account_code"].isna().any():
        raise ValueError(
            "Translated rows contain blank group account codes."
        )

    if translated["group_account_code"].astype(str).str.strip().eq("").any():
        raise ValueError(
            "Translated rows contain empty group account codes."
        )

    grouped = translated.groupby(
        [
            "group_account_code",
            "group_account_name",
            "account_type",
        ],
        dropna=False,
        sort=True,
    )

    rows = []

    for (account_code, account_name, account_type), group in grouped:
        debit = sum(
            (
                to_decimal(value)
                for value in group["debit_gbp_unrounded"]
            ),
            Decimal("0"),
        )

        credit = sum(
            (
                to_decimal(value)
                for value in group["credit_gbp_unrounded"]
            ),
            Decimal("0"),
        )

        source_rows = []

        for _, source in group.iterrows():
            source_rows.append({
                "entity_id": str(source["entity_id"]),
                "account_code": str(source["account_code"]),
                "source_file": str(source["source_file"]),
                "source_row": str(source["source_row"]),
                "journal_id": (
                    str(source["journal_id"])
                    if pd.notna(source["journal_id"])
                    and str(source["journal_id"]).strip()
                    else None
                ),
            })

        source_rows_json = json.dumps(
            source_rows,
            sort_keys=True,
        )

        rows.append({
            "group_account_code": account_code,
            "group_account_name": account_name,
            "account_type": account_type,
            "source_rows": source_rows_json,
            "debit_gbp_unrounded": debit,
            "credit_gbp_unrounded": credit,
            "net_balance_gbp_unrounded": debit - credit,
            "source_row_count": len(group),
            "source_entities": ", ".join(
                sorted(group["entity_id"].astype(str).unique())
            ),
        })

    consolidated_tb = pd.DataFrame(rows)

    debit_total = sum(
        consolidated_tb["debit_gbp_unrounded"],
        Decimal("0"),
    )

    credit_total = sum(
        consolidated_tb["credit_gbp_unrounded"],
        Decimal("0"),
    )

    return {
        "consolidated_tb": consolidated_tb,
        "translation_exceptions": exceptions,
        "translated_row_count": len(translated),
        "exception_row_count": len(exceptions),
        "debit_total_gbp_unrounded": debit_total,
        "credit_total_gbp_unrounded": credit_total,
        "difference_gbp_unrounded": debit_total - credit_total,
        "status": "DRAFT_TRANSLATED_TB_NOT_FINALIZED",
    }
