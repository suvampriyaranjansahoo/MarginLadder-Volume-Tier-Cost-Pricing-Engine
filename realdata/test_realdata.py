import json
from pathlib import Path

import pytest

from realdata import benchmark as bm
from realdata import bharat_forge_fy26 as bf
from realdata import ramkrishna_fy26 as rk
from realdata import sansera_fy26 as se

NUMBERS = json.loads((Path(__file__).resolve().parent.parent / "numbers.json").read_text(encoding="utf-8"))


def test_expenses_add_up_to_the_filing_total():
    p = bf.PNL
    parts = (p["cost_of_materials_consumed"] + p["purchases_of_stock_in_trade"] + p["changes_in_inventories"]
             + p["employee_benefit_expense"] + p["finance_costs"] + p["depreciation_and_amortisation"] + p["other_expenses"])
    assert parts == pytest.approx(p["total_expenses"], abs=0.1)


def test_profit_lines_chain_through():
    p = bf.PNL
    assert p["revenue_from_operations"] + p["other_income"] - p["total_expenses"] == pytest.approx(p["profit_before_exceptional_and_tax"], abs=0.1)
    assert p["profit_before_exceptional_and_tax"] + p["exceptional_items"] == pytest.approx(p["profit_before_tax"], abs=0.1)
    assert p["profit_before_tax"] - p["total_tax"] == pytest.approx(p["profit_continuing_operations"], abs=0.1)
    assert p["profit_continuing_operations"] + p["share_of_associates_and_jv"] == pytest.approx(p["total_profit_for_period"], abs=0.1)
    assert p["profit_attributable_to_owners"] + p["profit_attributable_to_nci"] == pytest.approx(p["total_profit_for_period"], abs=0.1)


def test_balance_sheet_balances():
    assert bm.balance_sheet_balances()


def test_segments_reconcile_to_revenue():
    total = sum(s["revenue"] for s in bf.SEGMENTS.values())
    assert total - bf.INTER_SEGMENT_REVENUE == pytest.approx(bf.PNL["revenue_from_operations"], abs=0.1)


def test_eps_agrees_with_profit_and_share_count():
    shares = bf.PNL["paid_up_equity_share_capital"] / bf.PNL["face_value_per_share_inr"]
    assert bf.PNL["profit_attributable_to_owners"] / shares == pytest.approx(bf.PNL["eps_basic_inr"], abs=0.01)


def test_recomputed_debt_equity_matches_the_ratio_the_company_reported():
    assert bm.metrics()["debt_to_equity"] == pytest.approx(bf.PNL["reported_debt_equity_ratio"], abs=0.005)


def test_recomputed_ebitda_is_within_one_percent_of_the_reported_figure():
    assert abs(bm.metrics()["reported_ebitda_gap_pct"]) < 0.01


def test_dupont_factors_multiply_to_roe():
    m = bm.metrics()
    direct = bf.PNL["total_profit_for_period"] / bf.BALANCE_SHEET["total_equity"]
    assert m["roe"] == pytest.approx(direct, abs=1e-9)


def test_stress_test_base_row_reproduces_the_case_irr():
    base = bm.working_capital_stress()[0]
    assert base["days"] == 45
    assert base["irr"] == pytest.approx(NUMBERS["irr_3yr"]["value"], abs=0.001)


def test_longer_working_capital_cycles_lower_the_irr():
    irrs = [r["irr"] for r in bm.working_capital_stress()]
    assert irrs == sorted(irrs, reverse=True)
    assert irrs[0] > irrs[-1]


def test_report_states_its_limits_and_the_price_date():
    text = bm.render()
    assert "not today's price" in text and bf.SHARE_PRICE_DATE in text
    assert "still hypothetical" in text
    assert "None" not in text


def test_every_hard_coded_source_is_an_https_link():
    for url in (bf.SOURCE_URL, se.SOURCE_URL, rk.SOURCE_URL, bf.SHARE_PRICE_SOURCE, *bf.REPORTED_PRESS_SOURCES):
        assert url.startswith("https://")


@pytest.mark.parametrize("company", [bf, se, rk])
def test_peer_expenses_and_profit_chain_reconcile(company):
    p = company.PNL
    expenses = sum(p[key] for key in ("cost_of_materials_consumed", "purchases_of_stock_in_trade", "changes_in_inventories",
                                      "employee_benefit_expense", "finance_costs", "depreciation_and_amortisation", "other_expenses"))
    assert expenses == pytest.approx(p["total_expenses"], abs=0.1)
    assert p["revenue_from_operations"] + p["other_income"] - p["total_expenses"] == pytest.approx(p["profit_before_exceptional_and_tax"], abs=0.1)
    assert p["profit_before_exceptional_and_tax"] + p["exceptional_items"] == pytest.approx(p["profit_before_tax"], abs=0.1)


@pytest.mark.parametrize("company", [bf, se, rk])
def test_peer_balance_sheets_and_ebitda_identity(company):
    assert bm.peer_balance_sheet_balances(company)
    assert abs(bm.metrics(company)["reported_ebitda_gap_pct"]) < 0.01


def test_peer_stress_cases_are_ordered_and_include_all_three_reference_points():
    rows = bm.working_capital_stress()
    assert [r["days"] for r in rows] == [45, 75, 78, 105]
    assert [r["irr"] for r in rows] == sorted((r["irr"] for r in rows), reverse=True)


def test_stress_never_uses_the_cash_cycle_as_a_revenue_multiplier():
    ms = bm.engine_sample_material_share()
    # Bharat Forge: DSO 85, inventory days 195 and payable days 144 on material cost.
    days = bm.effective_revenue_days(85, 195, 144, ms)
    assert days == pytest.approx(85 + ms * (195 - 144))
    assert days < 85 + 195 - 144          # the old, invalid substitution gave 136


def test_effective_days_collapse_to_dso_when_inventory_and_payables_offset():
    assert bm.effective_revenue_days(60, 90, 90, 0.5) == 60
