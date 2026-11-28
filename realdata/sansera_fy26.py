"""Sansera Engineering Ltd, consolidated FY26 audited results (INR lakh).

Primary source: NSE integrated filing, board approval 21 May 2026, audited
year-to-date consolidated results. Retrieved 28 Nov 2026. The iXBRL cash-flow
tab contains a reconciliation anomaly documented in data_reconciliation_log;
cash-flow figures are intentionally not used in the peer benchmark.
"""
from __future__ import annotations

SOURCE_URL = (
    "https://nsearchives.nseindia.com/corporate/ixbrl/"
    "INTEGRATED_FILING_INDAS_162521_28052026113828_iXBRL_WEB.html"
)
COMPANY = "Sansera Engineering"
AUDITOR = "Deloitte Haskins & Sells"
UNIT = "INR lakh"
TAG = "Sourced"
REPORTED_EBITDA_CRORE = 632.1

PNL = {
    "revenue_from_operations": 349_791.70, "other_income": 5_945.40,
    "cost_of_materials_consumed": 150_362.40, "purchases_of_stock_in_trade": 0.0,
    "changes_in_inventories": -5_009.80, "employee_benefit_expense": 48_870.60,
    "finance_costs": 3_773.70, "depreciation_and_amortisation": 20_585.70,
    "other_expenses": 92_360.00, "total_expenses": 310_942.60,
    "profit_before_exceptional_and_tax": 44_794.50, "exceptional_items": -1_623.60,
    "profit_before_tax": 43_170.90, "total_tax": 10_525.80,
    "total_profit_for_period": 32_686.00, "profit_attributable_to_owners": 32_408.80,
    "paid_up_equity_share_capital": 1_246.60, "face_value_per_share_inr": 2.0,
    "eps_basic_inr": 52.09,
}

BALANCE_SHEET = {
    "inventories": 67_121.00, "trade_receivables_current": 62_702.60,
    "cash_and_cash_equivalents": 10_366.50, "other_bank_balances": 29_349.50,
    "current_investments": 179.30, "total_equity": 310_749.40,
    "borrowings_non_current": 23_920.80, "borrowings_current": 21_836.50,
    "trade_payables_current": 54_329.30, "total_assets": 449_467.60,
    "total_liabilities": 138_718.20,
}

# Do not use this for calculated metrics until the filing/PDF cash-flow issue is reconciled.
CASH_FLOW: dict[str, float] = {}
