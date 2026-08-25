#!/usr/bin/env python3
"""
06_repair_excel_coercion.py — Undo Excel's silent date conversion.

Excel reads a typed band like "3-5", "6-10", "11-20", "1-5" or "6-15" as a date
and stores it as one. The cell then shows a date and the original answer is gone
from view — but it is perfectly recoverable, because the month and day ARE the
two numbers that were typed.

    "3-5"    -> 2026-03-05  -> repaired to "3-5"
    "6-10"   -> 2026-06-10  -> repaired to "6-10"
    "11-20"  -> 2026-11-20  -> repaired to "11-20"
    "1-5"    -> 2026-01-05  -> repaired to "1-5"
    "6-15"   -> 2026-06-15  -> repaired to "6-15"

Values Excel cannot read as a date ("<3", ">20", "16-40", ">40", "n/a") survive
as text and are left alone.

The session date column is also checked: a d/m/yyyy date typed in a locale Excel
read as m/d/yyyy comes back with day and month swapped. That repair is only
applied where the rest of the column proves the intended order, and every change
is printed for you to confirm against the booklets.

Usage:  python3 06_repair_excel_coercion.py <workbook.xlsx> [output.xlsx]
"""

import datetime as dt
import os
import shutil
import sys
from openpyxl import load_workbook

BAND_COLUMNS = {"experience_band", "machines_band"}
DATE_COLUMN = "date"
VALID_BANDS = {
    "experience_band": {"<3", "3-5", "6-10", "11-20", ">20"},
    "machines_band": {"1-5", "6-15", "16-40", ">40", "n/a"},
}


def band_from_date(v):
    """A date stored in a band column encodes 'month-day' — the numbers typed."""
    return f"{v.month}-{v.day}"


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: 06_repair_excel_coercion.py <workbook.xlsx> [output.xlsx]")
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src.replace(".xlsx", "_repaired.xlsx")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copy(src, dst)

    wb = load_workbook(dst)
    ws = wb["Participants"]
    head = {str(c.value).strip(): i + 1 for i, c in enumerate(ws[1]) if c.value}

    changes, unresolved = [], []

    # ── band columns ────────────────────────────────────────────────────────
    for col in BAND_COLUMNS:
        if col not in head:
            continue
        ci = head[col]
        for r in range(2, ws.max_row + 1):
            cell = ws.cell(row=r, column=ci)
            v = cell.value
            if isinstance(v, (dt.datetime, dt.date)):
                new = band_from_date(v)
                if new in VALID_BANDS[col]:
                    changes.append((ws.cell(row=r, column=head["participant_code"]).value,
                                    col, v.strftime("%Y-%m-%d"), new))
                    cell.value = new
                    cell.number_format = "General"
                else:
                    unresolved.append((ws.cell(row=r, column=head["participant_code"]).value,
                                       col, v.strftime("%Y-%m-%d"), new))

    # ── session date column ─────────────────────────────────────────────────
    if DATE_COLUMN in head:
        ci = head[DATE_COLUMN]
        texts, dates = [], []
        for r in range(2, ws.max_row + 1):
            v = ws.cell(row=r, column=ci).value
            if isinstance(v, (dt.datetime, dt.date)):
                dates.append((r, v))
            elif isinstance(v, str) and v.strip():
                texts.append((r, v.strip()))

        # infer the intended order from the rows Excel left as text
        day_first = None
        for _, t in texts:
            parts = t.replace("-", "/").split("/")
            if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit():
                a, b = int(parts[0]), int(parts[1])
                if a > 12:
                    day_first = True
                    break
                if b > 12:
                    day_first = False
                    break
        # a text column of d/m/yyyy with a consistent single month also proves it
        if day_first is None and texts:
            months = set()
            for _, t in texts:
                parts = t.replace("-", "/").split("/")
                if len(parts) == 3 and parts[1].isdigit():
                    months.add(int(parts[1]))
            day_first = len(months) == 1

        for r, v in dates:
            code = ws.cell(row=r, column=head["participant_code"]).value
            if day_first and v.day <= 12:
                new = dt.date(v.year, v.day, v.month)
                changes.append((code, DATE_COLUMN, v.strftime("%Y-%m-%d"),
                                new.strftime("%Y-%m-%d")))
                ws.cell(row=r, column=ci).value = new.strftime("%Y-%m-%d")
                ws.cell(row=r, column=ci).number_format = "@"
            else:
                ws.cell(row=r, column=ci).value = v.strftime("%Y-%m-%d")
                ws.cell(row=r, column=ci).number_format = "@"

    wb.save(dst)

    print(f"Repaired workbook: {dst}\n")
    if changes:
        print(f"{len(changes)} value(s) restored:\n")
        print(f"  {'participant':<12} {'column':<18} {'Excel stored':<14} -> restored")
        for code, col, old, new in changes:
            print(f"  {str(code):<12} {col:<18} {old:<14} -> {new}")
    else:
        print("Nothing to repair — no date-coerced values found.")
    if unresolved:
        print(f"\n{len(unresolved)} value(s) could NOT be resolved automatically "
              f"— check these against the booklets:")
        for code, col, old, guess in unresolved:
            print(f"  {code}  {col}  stored {old}  (reads as '{guess}', "
                  f"not a valid band)")
    print("\nConfirm the restored values against the paper before analysing.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
