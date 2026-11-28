"""Add or refresh the public-data Peer benchmark sheet in the finance extension workbook.

Inputs are sourced FY26 consolidated filing values (INR lakh); ratio cells are
Excel formulas so the workbook remains inspectable. Run from repository root.
"""
from __future__ import annotations

import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Protocol, cast

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from realdata import bharat_forge_fy26 as bf  # noqa: E402
from realdata import ramkrishna_fy26 as rk  # noqa: E402
from realdata import sansera_fy26 as se  # noqa: E402
TARGET = ROOT / "model" / "MarginLadder_peer_benchmark_extension.xlsx"
INPUT_FILL = PatternFill("solid", fgColor="D9EAF7")
HEADER_FILL = PatternFill("solid", fgColor="0D655D")
WHITE_BOLD = Font(color="FFFFFF", bold=True)


class PeerSource(Protocol):
    COMPANY: str
    PNL: Mapping[str, float]
    BALANCE_SHEET: Mapping[str, float]


def _write_row(ws, row: int, label: str, key: str, modules: tuple[PeerSource, ...]) -> None:
    ws.cell(row, 1, label)
    for col, module in enumerate(modules, start=2):
        value = module.PNL.get(key, module.BALANCE_SHEET.get(key))
        cell = ws.cell(row, col, value)
        cell.fill = INPUT_FILL
        cell.number_format = '#,##0.0'


def build() -> None:
    modules = cast(tuple[PeerSource, ...], (bf, se, rk))
    wb = load_workbook(TARGET)
    if "Peer benchmark" in wb.sheetnames:
        del wb["Peer benchmark"]
    ws = wb.create_sheet("Peer benchmark")
    ws.sheet_view.showGridLines = False
    ws["A1"] = "FY26 public peer benchmark — audited consolidated NSE filings"
    ws["A2"] = "Sourced inputs are blue; ratios and identity checks are formula-driven. INR lakh unless stated."
    ws["A3"] = "Range reference only: not a forecast or a representation of the hypothetical MarginLadder company."
    ws.merge_cells("A1:D1")
    ws.merge_cells("A2:D2")
    ws.merge_cells("A3:D3")
    for cell in (ws["A1"], ws["A2"], ws["A3"]):
        cell.font = Font(bold=cell.coordinate == "A1", size=14 if cell.coordinate == "A1" else 10)
    headers = ["Sourced input / derived ratio", *[m.COMPANY for m in modules]]
    for header_col, value in enumerate(headers, start=1):
        cell = ws.cell(5, header_col, value)
        cell.fill, cell.font = HEADER_FILL, WHITE_BOLD
    rows = [
        ("Revenue from operations", "revenue_from_operations"),
        ("Profit before exceptional items and tax", "profit_before_exceptional_and_tax"),
        ("Finance costs", "finance_costs"),
        ("Depreciation and amortisation", "depreciation_and_amortisation"),
        ("Other income", "other_income"),
        ("Cost of materials consumed", "cost_of_materials_consumed"),
        ("Purchases of stock-in-trade", "purchases_of_stock_in_trade"),
        ("Changes in inventories", "changes_in_inventories"),
        ("Employee benefit expense", "employee_benefit_expense"),
        ("Total equity", "total_equity"),
        ("Borrowings, non-current", "borrowings_non_current"),
        ("Borrowings, current", "borrowings_current"),
        ("Inventories", "inventories"),
        ("Trade receivables, current", "trade_receivables_current"),
        ("Trade payables, current", "trade_payables_current"),
        ("Total assets", "total_assets"),
        ("Total liabilities", "total_liabilities"),
    ]
    for row, (label, key) in enumerate(rows, start=6):
        _write_row(ws, row, label, key, modules)
    ratio_start = 25
    ratios = [
        ("Derived EBITDA", "=B7+B8+B9-B10", "=C7+C8+C9-C10", "=D7+D8+D9-D10"),
        ("Derived EBITDA margin", "=B25/B6", "=C25/C6", "=D25/D6"),
        ("Derived material share", "=(B11+B12+B13)/B6", "=(C11+C12+C13)/C6", "=(D11+D12+D13)/D6"),
        ("Derived receivable days", "=B19/B6*365", "=C19/C6*365", "=D19/D6*365"),
        ("Derived inventory days", "=B18/(B11+B12+B13)*365", "=C18/(C11+C12+C13)*365", "=D18/(D11+D12+D13)*365"),
        ("Derived payable days", "=B20/(B11+B12+B13)*365", "=C20/(C11+C12+C13)*365", "=D20/(D11+D12+D13)*365"),
        ("Derived cash conversion cycle", "=B28+B29-B30", "=C28+C29-C30", "=D28+D29-D30"),
        ("Derived debt / equity", "=(B16+B17)/B15", "=(C16+C17)/C15", "=(D16+D17)/D15"),
        ("Balance-sheet check", "=B21=B15+B22", "=C21=C15+C22", "=D21=D15+D22"),
    ]
    for row, (label, *formulas) in enumerate(ratios, start=ratio_start):
        ws.cell(row, 1, label)
        for formula_col, formula in enumerate(formulas, start=2):
            ws.cell(row, formula_col, formula)
            if row in {26, 27, 32}:
                ws.cell(row, formula_col).number_format = "0.0%"
            elif row in {28, 29, 30, 31}:
                ws.cell(row, formula_col).number_format = "0.0"
    ws["A36"] = "Case working-capital sensitivity (formula-driven links to case values)"
    ws["A37"], ws["B37"], ws["C37"], ws["D37"] = "Scenario", "Days", "3-year IRR", "Cash payback (years)"
    for cell in ws[37]:
        cell.fill, cell.font = HEADER_FILL, WHITE_BOLD
    from finance.full_model import peer_calibrated_scenarios
    for row, result in enumerate(peer_calibrated_scenarios(), start=38):
        label = str(result["scenario"])
        days = int(result["working_capital_days"] or 0)
        ws.cell(row, 1, label)
        ws.cell(row, 2, days).fill = INPUT_FILL
        ws.cell(row, 3, f"={result['irr']}")
        ws.cell(row, 4, f"={result['payback_years']}")
        ws.cell(row, 3).number_format = "0.0%"
        ws.cell(row, 4).number_format = "0.00"
    ws["A43"] = "IRR/payback sensitivity is calculated in finance.full_model and documented in the generated benchmark report."
    ws.column_dimensions["A"].width = 44
    for width_col in "BCD":
        ws.column_dimensions[width_col].width = 20
    ws.freeze_panes = "B6"
    wb.save(TARGET)
    print(f"updated {TARGET.relative_to(ROOT)}")


if __name__ == "__main__":
    build()
