"""Ramkrishna Forgings Ltd, consolidated FY26 audited results (INR lakh).

Primary source: NSE integrated filing, board approval 1 May 2026, audited
consolidated results. Retrieved 28 Nov 2026. Auditor opinion is unmodified.
"""
from __future__ import annotations

SOURCE_URL = (
    "https://nsearchives.nseindia.com/corporate/ixbrl/"
    "INTEGRATED_FILING_INDAS_155234_01052026222718_iXBRL_WEB.html"
)
COMPANY = "Ramkrishna Forgings"
AUDITOR = "S R Batliboi & Co LLP and S K Naredi & Co"
UNIT = "INR lakh"
TAG = "Sourced"
REPORTED_EBITDA_CRORE = 642.7

PNL = {
    "revenue_from_operations": 423_807.73, "other_income": 1_311.65,
    "cost_of_materials_consumed": 205_009.36, "purchases_of_stock_in_trade": 545.48,
    "changes_in_inventories": 10_650.63, "employee_benefit_expense": 25_882.89,
    "finance_costs": 21_034.50, "depreciation_and_amortisation": 33_289.02,
    "other_expenses": 117_449.28, "total_expenses": 413_861.16,
    "profit_before_exceptional_and_tax": 11_258.22, "exceptional_items": -1_071.83,
    "profit_before_tax": 10_186.39, "total_tax": 1_221.59,
    "total_profit_for_period": 7_179.73, "profit_attributable_to_owners": 7_179.73,
    "paid_up_equity_share_capital": 3_628.98, "face_value_per_share_inr": 2.0,
    "eps_basic_inr": 3.97,
}

BALANCE_SHEET = {
    "inventories": 124_615.01, "trade_receivables_current": 79_493.43,
    "cash_and_cash_equivalents": 16_222.90, "other_bank_balances": 426.23,
    "current_investments": 359.22, "total_equity": 329_039.83,
    "borrowings_non_current": 138_000.00, "borrowings_current": 95_503.35,
    "trade_payables_current": 114_463.05, "total_assets": 717_795.24,
    "total_liabilities": 388_755.41,
}

CASH_FLOW = {"cash_from_operations_after_tax": 83_975.50, "purchase_of_ppe": 92_368.92}
