#!/usr/bin/env python3
"""
MATESTAIN BOM Generator
Creates a structured Bill of Materials Excel file for automation projects.

Usage:
    python 04-generate-bom.py --output BOM-SY-2026-001.xlsx \
        --project "Steam Boiler Control Upgrade" \
        --client "Acme Industrial LLC" \
        --client-code SY \
        --currency USD

Dependency:
    pip install openpyxl
"""

import argparse
from datetime import date
from pathlib import Path

import openpyxl
from openpyxl.styles import (
    Alignment, Border, Font, PatternFill, Side
)
from openpyxl.utils import get_column_letter

# Brand colors (hex without #)
BRAND_GREEN = "2F4A21"
BRAND_GOLD = "8B7D30"
BRAND_LIGHT_GOLD = "F5F0E0"
BRAND_LIGHT_GREEN = "EBF0E8"
WHITE = "FFFFFF"
HEADER_BG = "2F4A21"
SUBHEADER_BG = "8B7D30"
ALT_ROW = "F7F5F0"

THIN_BORDER = Border(
    left=Side(style="thin", color="CCCCCC"),
    right=Side(style="thin", color="CCCCCC"),
    top=Side(style="thin", color="CCCCCC"),
    bottom=Side(style="thin", color="CCCCCC"),
)

THICK_BOTTOM = Border(
    bottom=Side(style="medium", color=BRAND_GREEN),
)


def header_font(size=11, bold=True, color=WHITE):
    return Font(name="Segoe UI", size=size, bold=bold, color=color)


def body_font(size=10, bold=False, color="1A1A1A"):
    return Font(name="Segoe UI", size=size, bold=bold, color=color)


def header_fill(hex_color=HEADER_BG):
    return PatternFill("solid", fgColor=hex_color)


def center_align(wrap=False):
    return Alignment(horizontal="center", vertical="center", wrap_text=wrap)


def left_align(wrap=False):
    return Alignment(horizontal="left", vertical="center", wrap_text=wrap)


def set_col_widths(ws, widths: dict):
    for col_letter, width in widths.items():
        ws.column_dimensions[col_letter].width = width


def apply_table_header(ws, row, cols, labels):
    """Write column headers for a BOM sheet table."""
    for i, label in enumerate(labels):
        cell = ws.cell(row=row, column=i + 1, value=label)
        cell.font = header_font(size=10)
        cell.fill = header_fill(SUBHEADER_BG)
        cell.alignment = center_align(wrap=True)
        cell.border = THIN_BORDER


def add_bom_row(ws, row, values, alternate=False):
    fill = PatternFill("solid", fgColor=ALT_ROW) if alternate else PatternFill("solid", fgColor=WHITE)
    for i, val in enumerate(values):
        cell = ws.cell(row=row, column=i + 1, value=val)
        cell.font = body_font()
        cell.fill = fill
        cell.border = THIN_BORDER
        cell.alignment = left_align()


def create_summary_sheet(wb, project, client, client_code, currency, today):
    ws = wb.active
    ws.title = "SUMMARY"

    # Title block
    ws.merge_cells("A1:J1")
    title = ws["A1"]
    title.value = "BILL OF MATERIALS"
    title.font = Font(name="Segoe UI", size=18, bold=True, color=WHITE)
    title.fill = header_fill(HEADER_BG)
    title.alignment = center_align()
    ws.row_dimensions[1].height = 36

    # Project info
    info = [
        ("Project", project),
        ("Client", client),
        ("Client Code", client_code),
        ("Document", f"BOM-{client_code}-{today.year}-001"),
        ("Date", str(today)),
        ("Currency", currency),
        ("Prepared by", "MATESTAIN"),
    ]
    for r, (label, val) in enumerate(info, start=2):
        ws.cell(row=r, column=1, value=label).font = Font(name="Segoe UI", size=10, bold=True, color=BRAND_GREEN)
        ws.cell(row=r, column=2, value=val).font = body_font()

    # Category summary table header
    hdr_row = len(info) + 3
    ws.cell(row=hdr_row, column=1, value="Category").font = header_font(10)
    ws.cell(row=hdr_row, column=1).fill = header_fill(HEADER_BG)
    ws.cell(row=hdr_row, column=1).alignment = left_align()
    ws.cell(row=hdr_row, column=2, value=f"Estimated Total ({currency})").font = header_font(10)
    ws.cell(row=hdr_row, column=2).fill = header_fill(HEADER_BG)
    ws.cell(row=hdr_row, column=2).alignment = center_align()
    ws.cell(row=hdr_row, column=3, value="Lead Time").font = header_font(10)
    ws.cell(row=hdr_row, column=3).fill = header_fill(HEADER_BG)
    ws.cell(row=hdr_row, column=3).alignment = center_align()
    ws.cell(row=hdr_row, column=4, value="Notes").font = header_font(10)
    ws.cell(row=hdr_row, column=4).fill = header_fill(HEADER_BG)
    ws.cell(row=hdr_row, column=4).alignment = left_align()

    categories = [
        ("PLC & Control Hardware", ""),
        ("Safety Hardware", ""),
        ("HMI & Visualization", ""),
        ("Network & Communication", ""),
        ("Remote Access (VPN)", ""),
        ("Software Licenses", ""),
        ("Accessories & Cables (estimate)", ""),
    ]
    for i, (cat, _) in enumerate(categories):
        r = hdr_row + 1 + i
        fill = PatternFill("solid", fgColor=ALT_ROW) if i % 2 == 0 else PatternFill("solid", fgColor=WHITE)
        ws.cell(row=r, column=1, value=cat).font = body_font(bold=True)
        ws.cell(row=r, column=1).fill = fill
        ws.cell(row=r, column=1).border = THIN_BORDER
        for c in [2, 3, 4]:
            ws.cell(row=r, column=c, value="").fill = fill
            ws.cell(row=r, column=c).border = THIN_BORDER

    total_row = hdr_row + 1 + len(categories)
    ws.cell(row=total_row, column=1, value="TOTAL (ex. shipping, taxes, duties)").font = header_font(10)
    ws.cell(row=total_row, column=1).fill = header_fill(HEADER_BG)
    ws.cell(row=total_row, column=2, value="").font = header_font(10)
    ws.cell(row=total_row, column=2).fill = header_fill(HEADER_BG)
    ws.cell(row=total_row, column=2).alignment = center_align()

    ws.column_dimensions["A"].width = 38
    ws.column_dimensions["B"].width = 22
    ws.column_dimensions["C"].width = 16
    ws.column_dimensions["D"].width = 30

    # Disclaimer
    disc_row = total_row + 2
    ws.merge_cells(f"A{disc_row}:D{disc_row}")
    disc = ws.cell(row=disc_row, column=1, value=(
        "⚠ Prices are estimates based on current distributor pricing. Final pricing subject to supplier quote at PO issuance. "
        "Hardware prices do not include import duties, local taxes, or freight."
    ))
    disc.font = Font(name="Segoe UI", size=9, italic=True, color="888888")
    disc.alignment = left_align(wrap=True)
    ws.row_dimensions[disc_row].height = 36


def create_hardware_sheet(wb, sheet_name, category_label, columns, sample_rows, col_widths):
    ws = wb.create_sheet(title=sheet_name)

    # Sheet title
    ws.merge_cells(f"A1:{get_column_letter(len(columns))}1")
    title = ws["A1"]
    title.value = f"BOM — {category_label}"
    title.font = Font(name="Segoe UI", size=14, bold=True, color=WHITE)
    title.fill = header_fill(HEADER_BG)
    title.alignment = center_align()
    ws.row_dimensions[1].height = 28

    apply_table_header(ws, 2, len(columns), columns)
    ws.row_dimensions[2].height = 22

    for i, row_data in enumerate(sample_rows):
        add_bom_row(ws, 3 + i, row_data, alternate=(i % 2 == 0))

    # Totals row (if pricing columns present)
    if "Unit Price" in columns and "Total" in columns:
        price_col = columns.index("Unit Price") + 1
        total_col = columns.index("Total") + 1
        last_data = 2 + len(sample_rows)
        total_r = last_data + 1
        ws.cell(row=total_r, column=total_col - 1, value="SUBTOTAL").font = header_font(10)
        ws.cell(row=total_r, column=total_col - 1).fill = header_fill(HEADER_BG)
        ws.cell(row=total_r, column=total_col).value = f"=SUM({get_column_letter(total_col)}3:{get_column_letter(total_col)}{last_data})"
        ws.cell(row=total_r, column=total_col).font = header_font(10)
        ws.cell(row=total_r, column=total_col).fill = header_fill(HEADER_BG)
        ws.cell(row=total_r, column=total_col).number_format = "#,##0.00"

    for col_letter, width in col_widths.items():
        ws.column_dimensions[col_letter].width = width


def build_bom(output_path: Path, project: str, client: str, client_code: str, currency: str):
    today = date.today()
    wb = openpyxl.Workbook()

    create_summary_sheet(wb, project, client, client_code, currency, today)

    # Common BOM columns for hardware sheets
    hw_columns = ["#", "Part Number", "Description", "Manufacturer", "Mfr. Part No.", "Qty", "Unit", "Unit Price", "Total", "Lead Time", "Preferred Supplier", "Notes"]
    hw_widths = {"A": 5, "B": 18, "C": 38, "D": 18, "E": 20, "F": 6, "G": 8, "H": 12, "I": 12, "J": 14, "K": 22, "L": 30}

    # Placeholder rows (2 empty rows per sheet)
    empty_row = ["", "", "→ Add part", "", "", "", "ea", "", "", "", "", ""]

    sheets = [
        ("PLC & CONTROL", "PLC & Control Hardware"),
        ("SAFETY", "Safety Hardware"),
        ("HMI & SCADA", "HMI & Visualization"),
        ("NETWORK", "Network & Communication"),
        ("REMOTE ACCESS", "Remote Access (VPN Device)"),
        ("SW LICENSES", "Software Licenses"),
    ]

    for sheet_name, label in sheets:
        create_hardware_sheet(
            wb,
            sheet_name,
            label,
            hw_columns,
            [list(empty_row), list(empty_row)],
            hw_widths,
        )

    # Accessories sheet (slightly different columns)
    acc_columns = ["#", "Description", "Qty", "Unit", "Unit Price (estimate)", "Total", "Notes"]
    acc_widths = {"A": 5, "B": 45, "C": 6, "D": 8, "E": 20, "F": 12, "G": 30}
    create_hardware_sheet(
        wb,
        "ACCESSORIES",
        "Accessories & Cables",
        acc_columns,
        [["", "→ Add accessory / cable", "", "m", "", "", ""], ["", "", "", "", "", "", ""]],
        acc_widths,
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(output_path))
    print(f"BOM created: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Generate MATESTAIN BOM Excel file")
    parser.add_argument("--output", default="04-bom.xlsx", help="Output .xlsx file path")
    parser.add_argument("--project", default="[Project Name]", help="Project name")
    parser.add_argument("--client", default="[Client Name]", help="Client name")
    parser.add_argument("--client-code", default="XX", help="Client code (2 letters)")
    parser.add_argument("--currency", default="USD", help="Currency code")
    args = parser.parse_args()

    build_bom(
        output_path=Path(args.output),
        project=args.project,
        client=args.client,
        client_code=args.client_code.upper(),
        currency=args.currency,
    )


if __name__ == "__main__":
    main()
