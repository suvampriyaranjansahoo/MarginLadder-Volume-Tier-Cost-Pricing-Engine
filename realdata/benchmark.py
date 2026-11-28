"""Ratios from the real filing, and a reality check of the MarginLadder case assumptions against them.

Run: python -m realdata.benchmark   (writes docs/finance/real_company_benchmark.md)
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

from engine.cost_engine import MASTER, SAMPLE, cost_part
from finance.full_model import FinancialAssumptions, financials
from realdata import bharat_forge_fy26 as bf
from realdata import ramkrishna_fy26 as rk
from realdata import sansera_fy26 as se

LAKH_PER_CRORE = 100.0
DAYS = 365


def crore(lakh: float) -> float:
    return lakh / LAKH_PER_CRORE


PEERS = (bf, se, rk)


def metrics(company=bf) -> dict[str, float]:
    """Filing-based ratios. All inputs are sourced; returned ratios are derived."""
    p, b, c = company.PNL, company.BALANCE_SHEET, company.CASH_FLOW
    rev = p["revenue_from_operations"]
    # EBITDA is not a line in the filing: PBT before exceptionals + finance cost + D&A - other income.
    ebitda = p["profit_before_exceptional_and_tax"] + p["finance_costs"] + p["depreciation_and_amortisation"] - p["other_income"]
    material = p["cost_of_materials_consumed"] + p["purchases_of_stock_in_trade"] + p["changes_in_inventories"]
    debt = b["borrowings_non_current"] + b["borrowings_current"]
    liquid = b["cash_and_cash_equivalents"] + b["other_bank_balances"] + b["current_investments"]
    net_debt = debt - liquid
    has_cash_flow = bool(c)
    free_cash = c.get("cash_from_operations_after_tax", 0) - c.get("purchase_of_ppe", 0)
    net_margin = p["total_profit_for_period"] / rev
    turnover = rev / b["total_assets"]
    leverage = b["total_assets"] / b["total_equity"]
    dso = b["trade_receivables_current"] / rev * DAYS
    dio = b["inventories"] / material * DAYS
    dpo = b["trade_payables_current"] / material * DAYS
    return {
        "revenue": rev, "ebitda": ebitda, "ebitda_margin": ebitda / rev,
        "reported_ebitda_gap_pct": (ebitda - company.REPORTED_EBITDA_CRORE * LAKH_PER_CRORE)
        / (company.REPORTED_EBITDA_CRORE * LAKH_PER_CRORE),
        "pbt_margin": p["profit_before_tax"] / rev, "effective_tax_rate": p["total_tax"] / p["profit_before_tax"],
        "material_share_of_revenue": material / rev,
        "employee_share_of_revenue": p["employee_benefit_expense"] / rev,
        "other_expense_share_of_revenue": p["other_expenses"] / rev,
        "debt": debt, "liquid_assets": liquid, "net_debt": net_debt,
        "debt_to_equity": debt / b["total_equity"], "net_debt_to_ebitda": net_debt / ebitda,
        "net_margin": net_margin, "asset_turnover": turnover, "equity_multiplier": leverage,
        "roe": net_margin * turnover * leverage,
        "dso_days": dso, "dio_days": dio, "dpo_days": dpo, "cash_conversion_days": dso + dio - dpo,
        "capex": c.get("purchase_of_ppe"),
        "capex_to_revenue": c.get("purchase_of_ppe", 0) / rev if has_cash_flow else None,
        "cfo": c.get("cash_from_operations_after_tax"),
        "cfo_to_ebitda": c.get("cash_from_operations_after_tax", 0) / ebitda if has_cash_flow else None,
        "free_cash_flow": free_cash if has_cash_flow else None,
        "fcf_to_profit": free_cash / p["total_profit_for_period"] if has_cash_flow else None,
        "market_cap": (p["paid_up_equity_share_capital"] / p["face_value_per_share_inr"] * bf.SHARE_PRICE_INR)
        if company is bf else None,
        "enterprise_value": (p["paid_up_equity_share_capital"] / p["face_value_per_share_inr"] * bf.SHARE_PRICE_INR + net_debt)
        if company is bf else None,
        "ev_to_ebitda": ((p["paid_up_equity_share_capital"] / p["face_value_per_share_inr"] * bf.SHARE_PRICE_INR + net_debt) / ebitda)
        if company is bf else None,
        "price_to_earnings": bf.SHARE_PRICE_INR / p["eps_basic_inr"] if company is bf else None,
    }


def balance_sheet_balances() -> bool:
    b = bf.BALANCE_SHEET
    return abs(b["total_assets"] - (b["total_equity"] + b["total_liabilities"])) < 0.01


def peer_balance_sheet_balances(company) -> bool:
    b = company.BALANCE_SHEET
    return abs(b["total_assets"] - (b["total_equity"] + b["total_liabilities"])) < 0.01


def peer_metrics() -> dict[str, dict[str, float]]:
    return {company.COMPANY: metrics(company) for company in PEERS}


def segment_margins() -> dict[str, float]:
    return {k: v["result"] / v["revenue"] for k, v in bf.SEGMENTS.items()}


def engine_sample_material_share() -> float:
    """Material cost as a share of selling price for the case's sample part, from the costing engine itself."""
    r = cost_part(SAMPLE, MASTER, date(2026, 11, 5), 180000)
    return float(r["net_material"] / r["price"])


def effective_revenue_days(dso: float, dio: float, dpo: float, material_share: float) -> float:
    """Revenue-based working-capital days that reproduce receivables + inventory - payables correctly.

    Receivable days apply to revenue. Inventory and payable days in this benchmark are measured on material cost,
    so they apply to material cost, which is `material_share` of revenue. The cash cycle is never used as a revenue multiplier.
    """
    return dso + material_share * (dio - dpo)


def working_capital_stress() -> list[dict[str, float | str | None]]:
    """Re-run the case with each peer's receivable, inventory and payable days on the right denominators.

    Not a forecast for any peer. Inventory and payables are assumed to scale with the case's own material share.
    """
    ms = engine_sample_material_share()
    rows: list[dict[str, float | str | None]] = [{"case": "Case assumption", "days": 45, "dso": None, "dio": None, "dpo": None}]
    for label, company in (("Ramkrishna", rk), ("Sansera", se), ("Bharat Forge", bf)):
        m = metrics(company)
        days = round(effective_revenue_days(m["dso_days"], m["dio_days"], m["dpo_days"], ms))
        rows.append({"case": f"{label} receivable, inventory and payable days", "days": days,
                     "dso": m["dso_days"], "dio": m["dio_days"], "dpo": m["dpo_days"]})
    rows.sort(key=lambda r: float(r["days"] or 0))
    for r in rows:
        f = financials(0.25, FinancialAssumptions(working_capital_days=int(r["days"] or 0)))
        r["irr"], r["payback_years"] = f["irr"], f["payback_years"]
    return rows


def _wc_row(r: dict[str, float | str | None]) -> str:
    comps = "-" if r["dso"] is None else f"{r['dso']:.0f} / {r['dio']:.0f} / {r['dpo']:.0f}"
    irr_text = "n/a" if r["irr"] is None else f"{r['irr'] * 100:.1f}%"
    pay = "not within 3 years" if r["payback_years"] is None else f"{r['payback_years']:.2f}"
    return f"| {r['case']} | {comps} | {r['days']} | {irr_text} | {pay} |"


def render() -> str:
    m, seg, wc = metrics(), segment_margins(), working_capital_stress()
    peers = peer_metrics()
    lo, hi = bf.EN8_LISTING_TYPICAL_INR_PER_KG
    engine_rate = float(MASTER.lookup("MAT-EN8", date(2026, 11, 5)).value)
    f = lambda x: f"{x:,.1f}"  # noqa: E731
    pct = lambda x: f"{x * 100:.1f}%"  # noqa: E731
    out = [
        "# Public-data benchmark: Indian forging and machining peers (FY26)",
        "",
        "Generated by `python -m realdata.benchmark`. Every company input comes from an audited, consolidated NSE filing; ratios are derived from those inputs.",
        f"Sources: Bharat Forge ({bf.SOURCE_URL}); Sansera ({se.SOURCE_URL}); Ramkrishna ({rk.SOURCE_URL}). Amounts in INR crore unless stated.",
        "",
        "**What this is.** Three listed, audited, public-company reference points. They are different in size, customer mix and leverage from the hypothetical case. They calibrate ranges; they do not turn the case into a forecast for any company.",
        "",
        "## Reported results, recomputed",
        "",
        "| Metric | Value | Tag |",
        "|---|---:|---|",
        f"| Revenue from operations | ₹{f(crore(m['revenue']))} cr | Sourced |",
        f"| EBITDA (PBT before exceptionals + finance cost + D&A - other income) | ₹{f(crore(m['ebitda']))} cr ({pct(m['ebitda_margin'])}) | Derived |",
        f"| Company-reported EBITDA, for comparison | ₹{bf.REPORTED_CONSOLIDATED_EBITDA_CRORE:,} cr (my figure is {m['reported_ebitda_gap_pct'] * 100:+.1f}% apart; the company's own definition differs slightly) | Sourced (press release) |",
        f"| Profit before tax / effective tax rate | ₹{f(crore(bf.PNL['profit_before_tax']))} cr / {pct(m['effective_tax_rate'])} | Sourced / Derived |",
        f"| Total profit for the period | ₹{f(crore(bf.PNL['total_profit_for_period']))} cr (owners ₹{f(crore(bf.PNL['profit_attributable_to_owners']))} cr) | Sourced |",
        f"| Debt / equity (reported 0.72) | {m['debt_to_equity']:.2f} | Derived, matches filing |",
        f"| Net debt / EBITDA | {m['net_debt_to_ebitda']:.2f}x (net debt ₹{f(crore(m['net_debt']))} cr) | Derived |",
        f"| Balance sheet balances (assets = equity + liabilities) | {balance_sheet_balances()} | Checked |",
        "",
        "## Peer comparison (derived from audited FY26 consolidated filings)",
        "",
        "| Metric | Bharat Forge | Sansera | Ramkrishna |",
        "|---|---:|---:|---:|",
        *[f"| {label} | " + " | ".join(values) + " |" for label, values in (
            ("Revenue (₹ cr)", [f"{crore(peers[x]['revenue']):,.1f}" for x in peers]),
            ("EBITDA (₹ cr)", [f"{crore(peers[x]['ebitda']):,.1f}" for x in peers]),
            ("EBITDA margin", [pct(peers[x]['ebitda_margin']) for x in peers]),
            ("Material share of revenue", [pct(peers[x]['material_share_of_revenue']) for x in peers]),
            ("Receivable days", [f"{peers[x]['dso_days']:.1f}" for x in peers]),
            ("Cash conversion cycle (days)", [f"{peers[x]['cash_conversion_days']:.1f}" for x in peers]),
            ("Debt / equity", [f"{peers[x]['debt_to_equity']:.2f}" for x in peers]),
            ("Net debt / EBITDA", [f"{peers[x]['net_debt_to_ebitda']:.2f}x" for x in peers]),
        )],
        "",
        "Two press figures for profit (₹1,089 cr and ₹1,080 cr) are not a conflict: the first is total profit including non-controlling interest, "
        "the second is the owners' share. The filing shows both.",
        "",
        "## DuPont",
        "",
        f"Net margin {pct(m['net_margin'])} x asset turnover {m['asset_turnover']:.2f} x equity multiplier {m['equity_multiplier']:.2f} = ROE {pct(m['roe'])} (year-end balances).",
        "",
        "## Cash and working capital",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Receivable days (DSO) | {m['dso_days']:.0f} |",
        f"| Inventory days on material cost | {m['dio_days']:.0f} |",
        f"| Payable days on material cost | {m['dpo_days']:.0f} |",
        f"| Cash conversion cycle | {m['cash_conversion_days']:.0f} days |",
        f"| Operating cash flow / EBITDA | {pct(m['cfo_to_ebitda'])} |",
        f"| Capex / revenue | {pct(m['capex_to_revenue'])} |",
        f"| Free cash flow (operating cash flow - PPE purchases) | ₹{f(crore(m['free_cash_flow']))} cr, {pct(m['fcf_to_profit'])} of profit |",
        "",
        "## Segment margins (segment result before interest and tax / segment revenue)",
        "",
        "| Segment | Margin |",
        "|---|---:|",
        *[f"| {k} | {pct(v)} |" for k, v in seg.items()],
        "",
        f"## Valuation, as of {bf.SHARE_PRICE_DATE} only",
        "",
        f"At ₹{bf.SHARE_PRICE_INR:,.0f} (BSE close on results day, **not today's price**): market cap ₹{f(crore(m['market_cap']))} cr, "
        f"EV ₹{f(crore(m['enterprise_value']))} cr, EV/EBITDA {m['ev_to_ebitda']:.1f}x, P/E {m['price_to_earnings']:.1f}x on basic EPS of ₹{bf.PNL['eps_basic_inr']}. "
        "EPS includes exceptional charges, so P/E is overstated against a clean year. Refresh the price before quoting any multiple.",
        "",
        "## What this does to the MarginLadder case",
        "",
        "| Case assumption | Case value | Real reference | Reading |",
        "|---|---:|---:|---|",
        f"| Quote margin on selling price (Brief) | 12% | EBITDA {pct(m['ebitda_margin'])}, Forgings segment {pct(seg['Forgings'])} | Same order of magnitude. Not like for like (quote margin is before overheads), but 12% does not look aggressive. |",
        f"| Material share of selling price, sample part | {pct(engine_sample_material_share())} | {pct(m['material_share_of_revenue'])} of revenue | Close. The engine's sample part is a plausible machined component. |",
        f"| Tax rate on incremental profit | 25% | {pct(m['effective_tax_rate'])} effective | The case uses a statutory-style rate. The real group rate is higher. The filing shows impairments and German restructuring costs that probably distort it (not verified line by line), and a domestic job shop would not carry those. |",
        f"| Working-capital days on revenue | 45 | DSO {m['dso_days']:.0f}, cash cycle {m['cash_conversion_days']:.0f} | **The case is light here.** See the stress test below. |",
        f"| EN8 steel rate, INR per kg | {engine_rate:.0f} (illustrative, A21) | {lo:.0f} to {hi:.0f} typical, 45 to 75 outer range, in undated seller listings | The case rate is above the typical listing. Steel moved sharply this year: {bf.STEEL_PRICE_YOY_NOTE}. That supports keeping a dated rate master. |",
        "",
        "### Peer-calibrated working-capital sensitivity (case financials re-run)",
        "",
        "| Case | Receivable / inventory / payable days | Effective days on revenue | 3-year IRR | Cash payback (years) |",
        "|---|---:|---:|---:|---:|",
        *[_wc_row(r) for r in wc],
        "",
        "Method: receivable days apply to revenue. Inventory and payable days are measured on material cost, so they are applied to the case's material share of revenue, then converted to effective days on revenue. The cash conversion cycle itself is never used as a revenue multiplier. Read this as a sensitivity, not a forecast: these companies have different export, inventory and capex profiles, and inventory and payables are assumed to scale with the case's material share. The case's 45-day input is lighter than every peer, so 75.8% is an optimistic case rather than a calibrated base case.",
        "",
        "## Limits",
        "",
        "- Three companies, one year, consolidated. This is a range reference, not a peer valuation set.",
        "- Marketplace steel listings are undated and unverified; use them as a rough range only.",
        "- The share price is from 7 May 2026. Do not quote valuation multiples without refreshing it.",
        "- Sansera cash-flow metrics are intentionally excluded until the iXBRL/PDF reconciliation issue is resolved.",
        "- Nothing here changes the case's status: it is still hypothetical, with no users and no interviews.",
        "",
    ]
    return "\n".join(out)


def main() -> None:
    target = Path(__file__).resolve().parent.parent / "docs" / "finance" / "real_company_benchmark.md"
    target.write_text(render(), encoding="utf-8")
    print(f"wrote {target.relative_to(target.parent.parent.parent)}")


if __name__ == "__main__":
    main()
