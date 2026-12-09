"""Build the HW06 test-case workbook from the audited Markdown tables."""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "HW6" / "reports" / "23120216_HW06_TestCases.xlsx"
SOURCES = [
    (
        "API1_Users_Me",
        "API 1",
        "PUT /api/users/me",
        ROOT / "HW6" / "docs" / "api1_users_me_testcases.md",
        "Combined Newman run; per-API breakdown unavailable.",
    ),
    (
        "API2_Checkout",
        "API 2",
        "POST /api/checkout",
        ROOT / "HW6" / "docs" / "api2_checkout_testcases.md",
        "Combined Newman run; per-API breakdown unavailable.",
    ),
    (
        "API3_Admin_Coupons",
        "API 3",
        "POST /api/admin/coupons",
        ROOT / "HW6" / "docs" / "api3_admin_coupons_testcases.md",
        "Data-driven suite: 6 iterations, 12 requests, 30 assertions, 0 failures.",
    ),
]

HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(color="FFFFFF", bold=True)
TITLE_FONT = Font(size=16, bold=True, color="1F1F1F")
WRAP = Alignment(vertical="top", wrap_text=True)


def parse_markdown_table(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    header_index = next(
        (index for index, line in enumerate(lines) if line.startswith("| TC_ID |")),
        None,
    )
    if header_index is None:
        raise ValueError(f"No TC_ID Markdown table found in {path}")

    headers = [cell.strip() for cell in lines[header_index].strip("|").split("|")]
    rows = []
    for line in lines[header_index + 1 :]:
        if not line.startswith("|"):
            if rows:
                break
            continue
        if set(line.replace("|", "").replace("-", "").replace(":", "").strip()) == set():
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != len(headers):
            raise ValueError(
                f"Table width mismatch in {path}: expected {len(headers)}, "
                f"got {len(cells)} in {line}"
            )
        if cells[0] == "---" or cells[0] == "TC_ID":
            continue
        rows.append(cells)

    if not rows:
        raise ValueError(f"No test cases found in {path}")
    return headers, rows


def style_table(sheet, header_row, data_end_row):
    for cell in sheet[header_row]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = WRAP
    sheet.freeze_panes = f"A{header_row + 1}"
    sheet.auto_filter.ref = f"A{header_row}:{get_column_letter(sheet.max_column)}{data_end_row}"
    for row in sheet.iter_rows(min_row=header_row + 1, max_row=data_end_row):
        for cell in row:
            cell.alignment = WRAP
    for column_cells in sheet.columns:
        letter = get_column_letter(column_cells[0].column)
        max_len = max((len(str(cell.value or "")) for cell in column_cells), default=0)
        sheet.column_dimensions[letter].width = min(max(max_len + 2, 14), 52)


def main():
    workbook = Workbook()
    summary = workbook.active
    summary.title = "Summary"
    summary["A1"] = "HW06 API Test Cases — Student 23120216"
    summary["A1"].font = TITLE_FONT
    summary.merge_cells("A1:G1")
    summary["A2"] = (
        "Audit status reflects specification support, not runtime pass/fail."
    )
    summary.merge_cells("A2:G2")

    summary_headers = [
        "API",
        "Endpoint",
        "Test Cases",
        "VALID",
        "INCOMPLETE",
        "INVALID",
        "Execution Evidence",
    ]
    for column, header in enumerate(summary_headers, start=1):
        summary.cell(row=4, column=column, value=header)

    parsed = []
    for sheet_name, label, endpoint, source, execution in SOURCES:
        headers, rows = parse_markdown_table(source)
        status_column = headers.index("Audit_Status")
        status_counts = {"VALID": 0, "INCOMPLETE": 0, "INVALID": 0}
        ids = set()
        for row in rows:
            case_id = row[headers.index("TC_ID")]
            if case_id in ids:
                raise ValueError(f"Duplicate test case ID {case_id} in {source}")
            ids.add(case_id)
            status = row[status_column]
            if status not in status_counts:
                raise ValueError(f"Unexpected Audit_Status {status!r} in {source}")
            status_counts[status] += 1
        parsed.append((sheet_name, label, endpoint, headers, rows, status_counts, execution))

        sheet = workbook.create_sheet(sheet_name)
        sheet.append(headers)
        for row in rows:
            sheet.append(row)
        style_table(sheet, 1, sheet.max_row)

        summary.append(
            [
                label,
                endpoint,
                len(rows),
                status_counts["VALID"],
                status_counts["INCOMPLETE"],
                status_counts["INVALID"],
                execution,
            ]
        )

    total_row = summary.max_row + 1
    summary.cell(row=total_row, column=1, value="TOTAL")
    for column in range(3, 7):
        summary.cell(
            row=total_row,
            column=column,
            value=f"=SUM({get_column_letter(column)}5:{get_column_letter(column)}{total_row - 1})",
        )
    summary.cell(
        row=total_row,
        column=7,
        value="Full combined regression: 220 requests, 517 assertions, 0 failures; per-API breakdown unavailable.",
    )
    summary.cell(row=total_row + 2, column=1, value="Coupon data-driven execution")
    summary.cell(
        row=total_row + 2,
        column=2,
        value="6 iterations; 12 requests; 30 assertions; 0 failures.",
    )
    summary.cell(row=total_row + 3, column=1, value="CI sample runs")
    summary.cell(
        row=total_row + 3,
        column=2,
        value="Pass: run 48230707685. Fail sample: run 48230378514 (one expected validation assertion failed before fix).",
    )
    for cell in summary[4]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = WRAP
    for row in summary.iter_rows(min_row=5, max_row=summary.max_row):
        for cell in row:
            cell.alignment = WRAP
    summary.freeze_panes = "A5"
    summary.column_dimensions["A"].width = 28
    summary.column_dimensions["B"].width = 35
    summary.column_dimensions["C"].width = 14
    summary.column_dimensions["D"].width = 14
    summary.column_dimensions["E"].width = 18
    summary.column_dimensions["F"].width = 14
    summary.column_dimensions["G"].width = 70

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(OUTPUT)
    print(f"Created {OUTPUT}")
    for sheet_name, label, _endpoint, _headers, rows, counts, _execution in parsed:
        print(
            f"{sheet_name}: {len(rows)} test cases; "
            f"VALID={counts['VALID']}, INCOMPLETE={counts['INCOMPLETE']}, "
            f"INVALID={counts['INVALID']}"
        )


if __name__ == "__main__":
    main()
