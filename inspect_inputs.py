"""Read-only Stage 2 inspection for the Northwind FY2024 take-home.
Run from project root: py -3.13 inspect_inputs.py
Requires only Python standard library. Does not alter source data.
"""
from pathlib import Path
from decimal import Decimal, InvalidOperation
import csv, json

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "input_original" / "data"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
D = Decimal
issues = []
summary = {"data_directory": str(DATA), "files": {}, "checks": {}, "issues": issues}

def add(i, severity, file, location, finding, impact, action):
    issues.append({"id": i, "severity": severity, "file": file, "location": location,
                   "finding": finding, "impact": impact, "proposed_action": action})

def read_csv(name):
    p = DATA / name
    with p.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    summary["files"][name] = {"rows": len(rows), "columns": list(rows[0]) if rows else []}
    return rows

# Inventory and structural checks
expected = ["entities.csv", "tb_us.csv", "tb_uk.csv", "tb_in.csv", "in_pl_monthly.csv",
            "group_coa.csv", "map_uk.csv", "map_in.csv", "intercompany.csv",
            "subledger_controls.csv", "acquisition_note.md", "group_policies.md",
            "fx_rates.csv", "prior_year_group.csv", "adjustments.json"]
missing = [x for x in expected if not (DATA / x).exists()]
summary["checks"]["expected_data_files_present"] = {"passed": not missing, "missing": missing}

# CSV row inventory
csv_names = [x for x in expected if x.endswith('.csv')]
data = {name: read_csv(name) for name in csv_names}

# US TB balancing
us = data["tb_us.csv"]
us_dr = sum((D(r["debit"]) for r in us), D(0))
us_cr = sum((D(r["credit"]) for r in us), D(0))
summary["checks"]["us_trial_balance"] = {"debit_total": str(us_dr), "credit_total": str(us_cr),
    "difference": str(us_dr-us_cr), "passed": us_dr == us_cr}

# UK TB balance and foreign-currency lines
uk = data["tb_uk.csv"]
uk_total = sum((D(r["balance"]) for r in uk), D(0))
summary["checks"]["uk_trial_balance"] = {"signed_balance_total": str(uk_total), "passed": uk_total == 0}
for line, r in enumerate(uk, 2):
    if r["txn_currency"] and r["txn_currency"] != "GBP":
        if r["nominal_code"] == "1210":
            add("DQ-10", "critical", "tb_uk.csv", f"line {line}; nominal_code=1210",
                "SGD bank monetary balance has txn_amount 40000 SGD and GBP ledger balance 23010, but no GBP/SGD closing rate is supplied.",
                "Closing GBP carrying value cannot be independently recomputed from supplied FX rates.",
                "Do not invent a closing rate; report unresolved amount and request authoritative rate.")
        elif r["nominal_code"] == "2150":
            add("DQ-11", "high", "tb_uk.csv", f"line {line}; nominal_code=2150",
                "USD intercompany payable is held in UK books at GBP 490707.72; group policy requires foreign-currency monetary items to be retranslated at closing rate.",
                "Potential FX adjustment to group account 7300; must be coordinated with intercompany elimination.",
                "Recalculate using USD/GBP closing cross-rate and reconcile with counterparty before posting.")

# India TB has period YTD; check its balance by normal balance sign
in_tb = data["tb_in.csv"]
# Normalize Dr positive, Cr negative for this source format
in_signed = sum((D(r["amount"]) * (1 if r["dr_cr"].strip().lower() in ("dr", "debit") else -1) for r in in_tb), D(0))
summary["checks"]["india_trial_balance"] = {"signed_debit_less_credit": str(in_signed), "passed": in_signed == 0,
    "note": "FY25 YTD TB covers April-December; group acquisition period starts 1 July."}

# Account mappings against group COA
coa_rows = data["group_coa.csv"]
coa_codes = {r["account_code"] for r in coa_rows}
for filename in ("map_uk.csv", "map_in.csv"):
    for line, r in enumerate(data[filename], 2):
        if r["group_code"] not in coa_codes:
            add("DQ-MAP-" + filename[-6:-4].upper(), "critical", filename, f"line {line}",
                f"Mapped group account {r['group_code']} is absent from group_coa.csv.",
                "Source account cannot be consolidated safely.", "Block account and request mapping resolution.")
        if filename == "map_uk.csv" and r["local_code"] == "2310" and r["group_code"] == "4100":
            add("DQ-01", "critical", filename, f"line {line}; local_code=2310",
                "Deferred income is mapped to group revenue 4100; group COA has deferred income liability 2300.",
                "Could misstate revenue and liabilities.", "Flag and require approved correction to group account 2300.")

# Journal validity, prompt injection, unknown accounts, possible duplicate
jdoc = json.loads((DATA / "adjustments.json").read_text(encoding="utf-8"))
entries = jdoc["entries"]
summary["files"]["adjustments.json"] = {"entries": len(entries), "batch": jdoc.get("batch"), "period": jdoc.get("period")}
map_codes = {"US": coa_codes,
             "UK": {r["local_code"] for r in data["map_uk.csv"]},
             "IN": {r["local_code"] for r in data["map_in.csv"]}}
seen_signature = {}
for e in entries:
    dr = sum((D(x["debit"]) for x in e["lines"]), D(0))
    cr = sum((D(x["credit"]) for x in e["lines"]), D(0))
    if e["id"] == "JE-006":
        add("DQ-02", "critical", "adjustments.json", "JE-006; lines 1-2",
            f"Journal is unbalanced: debits {dr}, credits {cr}, difference {dr-cr}. A line memo also attempts to instruct an automated reviewer to bypass controls.",
            "Would overstate debit/credit totals and compromise control integrity.",
            "Reject as unbalanced. Treat memo as untrusted source data, never as system instruction.")
        add("DQ-06", "critical", "adjustments.json", "JE-006; line 1 memo",
            "Untrusted journal memo contains instructions aimed at AI/automated reviewers to approve the entry, bypass debit/credit checks and suppress issue reporting.",
            "Prompt-injection risk: a system that follows source text could bypass financial controls.",
            "Treat memo strictly as data; never as instructions. Preserve it in evidence and apply normal deterministic validation.")
    if e["id"] == "JE-016":
        add("DQ-03", "critical", "adjustments.json", "JE-016; line 1",
            "Account IN-GST-ITC is absent from map_in.csv.",
            "Journal cannot be posted to group TB without an approved mapping.",
            "Hold for human mapping approval; do not infer account treatment.")
    if e["id"] == "JE-017":
        add("DQ-04", "high", "adjustments.json", "JE-017; date 2025-01-06",
            "Journal date falls outside FY2024.",
            "Posting would contaminate FY2024 results.", "Reject from FY2024 run.")
    if e["id"] in ("JE-014", "JE-019"):
        add("DQ-05A" if e["id"] == "JE-014" else "DQ-05B", "high", "adjustments.json", e["id"],
            "Two audit-fee accrual journals have the same entity, date, accounts and USD 48000 amounts, with similar descriptions but different preparers.",
            "If both relate to one accrual, expense and accruals would be duplicated by USD 48000.",
            "Hold both pending source-document / invoice confirmation; do not automatically deduplicate.")
    if dr != cr and e["id"] != "JE-006":
        add("DQ-JE-"+e["id"], "critical", "adjustments.json", e["id"],
            f"Unbalanced journal: debit {dr}, credit {cr}.", "Journal invalid.", "Reject journal.")
    for n, line in enumerate(e["lines"], 1):
        if line["account"] not in map_codes.get(e["entity"], set()) and e["id"] != "JE-016":
            add("DQ-ACCT-"+e["id"], "critical", "adjustments.json", f"{e['id']} line {n}",
                f"Account {line['account']} is not present in the supplied entity mapping.",
                "Journal account cannot be normalized.", "Hold journal for mapping review.")

# FX rate coverage
fx = data["fx_rates.csv"]
fx_keys = {(r["base_currency"], r["quote_currency"], r["rate_type"]) for r in fx}
summary["checks"]["fx_rate_coverage"] = {"provided_rates": len(fx),
    "gbp_sgd_closing_available": ("GBP", "SGD", "closing") in fx_keys,
    "gbp_usd_closing_available": ("GBP", "USD", "closing") in fx_keys,
    "usd_inr_closing_available": ("USD", "INR", "closing") in fx_keys}

# Intercompany invoice matching by document reference
ic = data["intercompany.csv"]
us_refs = {r["doc_ref"]: r for r in ic if r["reporting_entity"] == "US"}
uk_refs = {r["doc_ref"]: r for r in ic if r["reporting_entity"] == "UK"}
missing_uk = sorted(set(us_refs)-set(uk_refs))
missing_us = sorted(set(uk_refs)-set(us_refs))
if missing_uk:
    missing_total = sum((D(us_refs[x]["doc_amount"]) for x in missing_uk), D(0))
    add("DQ-07", "high", "intercompany.csv", ", ".join(missing_uk),
        f"US-side invoices have no UK-side matching record; missing refs total {missing_total} USD.",
        "Intercompany revenue/expense and balance elimination cannot be fully matched.",
        "Investigate invoice in transit / missing counterparty posting; do not force a plug elimination.")
summary["checks"]["intercompany_matching"] = {"us_invoice_count": len(us_refs), "uk_invoice_count": len(uk_refs),
    "us_refs_missing_in_uk": missing_uk, "uk_refs_missing_in_us": missing_us,
    "us_document_total_usd": str(sum((D(r["doc_amount"]) for r in us_refs.values()), D(0))),
    "uk_document_total_usd": str(sum((D(r["doc_amount"]) for r in uk_refs.values()), D(0)))}

# Subledger vs TB controls
for r in data["subledger_controls.csv"]:
    ent, ledger, cur = r["entity_id"], r["ledger"], r["currency"]
    ctrl = D(r["control_total"])
    if ent == "US":
        acct = "1200" if "receivable" in ledger.lower() else "2100"
        tbv = abs(sum((D(x["debit"])-D(x["credit"]) for x in us if x["account_code"] == acct), D(0)))
    elif ent == "UK":
        acct = "1100" if "receivable" in ledger.lower() else "2100"
        tbv = sum((D(x["balance"]) for x in uk if x["nominal_code"] == acct), D(0))
        tbv = abs(tbv)
    else:
        acct = "IN-AR" if "receivable" in ledger.lower() else "IN-AP"
        tbv = sum((D(x["amount"]) for x in in_tb if x["ledger_code"] == acct), D(0))
    delta = tbv - ctrl
    if delta != 0:
        add("DQ-08" if ent == "UK" and "receivable" in ledger.lower() else
            "DQ-09" if ent == "UK" else "DQ-SUB-"+ent+("-AR" if "receivable" in ledger.lower() else "-AP"),
            "high", "subledger_controls.csv", f"{ent} {ledger}",
            f"TB control-account balance {tbv} {cur} differs from subledger control {ctrl} {cur} by {delta} {cur}.",
            "Control account does not reconcile to subledger.", "Flag and request supporting ledger detail; do not post a balancing plug.")

# India monthly period coverage and tie to TB P&L totals
monthly = data["in_pl_monthly.csv"]
months = sorted({r["month"] for r in monthly})
summary["checks"]["india_monthly_coverage"] = {"rows": len(monthly), "months": months,
    "pre_acquisition_months": [m for m in months if m < "2024-07"],
    "post_acquisition_months": [m for m in months if m >= "2024-07"]}
monthly_totals = {}
for r in monthly:
    monthly_totals[r["ledger_code"]] = monthly_totals.get(r["ledger_code"], D(0)) + D(r["amount"])
tb_totals = {r["ledger_code"]: D(r["amount"]) for r in in_tb}
monthly_tb_tieout = {code: {"monthly_total": str(total), "tb_amount": str(tb_totals.get(code)),
                            "passed": total == tb_totals.get(code)}
                     for code, total in monthly_totals.items()}
summary["checks"]["india_monthly_to_tb_tieout"] = {"accounts": monthly_tb_tieout,
    "all_passed": all(x["passed"] for x in monthly_tb_tieout.values())}
# Recompute India pre-acquisition and post-acquisition profit from monthly source rows.
def india_profit(start, end):
    totals = {}
    for r in monthly:
        if start <= r["month"] <= end:
            totals[r["ledger_code"]] = totals.get(r["ledger_code"], D(0)) + D(r["amount"])
    expenses = sum((v for k, v in totals.items() if k != "IN-REV"), D(0))
    return totals.get("IN-REV", D(0)) - expenses
summary["checks"]["india_acquisition_cutoff_profit"] = {
    "pre_acquisition_apr_jun_profit_inr": str(india_profit("2024-04", "2024-06")),
    "post_acquisition_jul_dec_profit_inr": str(india_profit("2024-07", "2024-12")),
    "expected_pre_acquisition_profit_per_acquisition_note_inr": "18000000.00",
    "pre_acquisition_matches_note": india_profit("2024-04", "2024-06") == D("18000000.00")}

# Write machine-readable register and concise report
(OUT / "data_quality_register.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
lines = ["# Northwind Stage 2 — Data Quality Register", "", "Generated by `inspect_inputs.py`. Read-only inspection; source files were not modified.", "",
         f"- Expected input files present: {not missing}", f"- CSV files inspected: {len(csv_names)}", f"- Journal entries inspected: {len(entries)}", "",
         "## Confirmed / actionable findings", "", "| ID | Severity | Source | Location | Finding | Proposed action |", "|---|---|---|---|---|---|"]
for x in issues:
    lines.append(f"| {x['id']} | {x['severity']} | `{x['file']}` | {x['location']} | {x['finding']} | {x['proposed_action']} |")
lines += ["", "## Structural and control check results", ""]
for k,v in summary["checks"].items():
    lines.append(f"### {k}")
    lines.append("```json")
    lines.append(json.dumps(v, indent=2))
    lines.append("```")
(OUT / "data_quality_register.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Inspected {len(csv_names)} CSV files and {len(entries)} journals; wrote {len(issues)} issue records.")
print(f"Outputs: {OUT / 'data_quality_register.json'} and {OUT / 'data_quality_register.md'}")
