#!/usr/bin/env python3
"""
09_verify_workbook.py — Prove the data-entry workbook round-trips correctly.

Fills a COPY of the workbook with the simulated responses, reads it back through
workbook_io, and checks that every cell matches the source CSV. Then recalculates
the copy with LibreOffice so the built-in formulas can be checked for errors and
against the known analysis values.

Nothing here touches the blank workbook that ships in the package.

Usage:  python3 09_verify_workbook.py [scenario_csv]
"""

import os
import shutil
import subprocess
import sys
import pandas as pd
from openpyxl import load_workbook

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from workbook_io import read_workbook, PARTICIPANT_FIELDS, CASE_ITEMS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLANK = os.path.join(ROOT, "EXPERT_EVALUATION_DATA_ENTRY.xlsx")
FILLED = os.path.join(ROOT, "data", "_verify_filled.xlsx")
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    ROOT, "data", "expert_eval_responses_SIMULATED_A.csv")
N_CARDS = 12


def fill(src_csv):
    shutil.copy(BLANK, FILLED)
    df = pd.read_csv(src_csv, dtype=object)
    wb = load_workbook(FILLED)

    ws = wb["Participants"]
    head = {str(c.value): i + 1 for i, c in enumerate(ws[1])}
    for r, (_, row) in enumerate(df.iterrows(), start=2):
        for f in PARTICIPANT_FIELDS:
            v = row.get(f)
            if pd.notna(v) and str(v) != "":
                ws.cell(row=r, column=head[f],
                        value=int(v) if str(v).isdigit() else v)

    ws = wb["Cases"]
    head = {str(c.value): i + 1 for i, c in enumerate(ws[1])}
    r = 2
    for _, row in df.iterrows():
        for pos in range(1, N_CARDS + 1):
            ws.cell(row=r, column=head["participant_code"], value=row["participant_code"])
            ws.cell(row=r, column=head["card_position"], value=pos)
            for it in CASE_ITEMS:
                v = row.get(f"case{pos}_{it}")
                if pd.notna(v) and str(v) != "":
                    ws.cell(row=r, column=head[it], value=int(float(v)))
            for src, dst in (("c6", "c6_would_act"), ("c7", "c7_what_instead")):
                v = row.get(f"case{pos}_{src}")
                if pd.notna(v) and str(v) != "":
                    ws.cell(row=r, column=head[dst], value=v)
            r += 1
    wb.save(FILLED)
    return df


def compare(df):
    back = read_workbook(FILLED)
    bad = 0
    for _, s in df.iterrows():
        code = s["participant_code"]
        t = back[back["participant_code"] == code]
        if t.empty:
            print(f"  MISSING participant {code}")
            bad += 1
            continue
        t = t.iloc[0]
        for col in df.columns:
            if col not in back.columns:
                continue
            a = "" if pd.isna(s[col]) else str(s[col]).strip()
            b = "" if pd.isna(t[col]) else str(t[col]).strip()
            try:
                if a != "" and b != "" and float(a) == float(b):
                    continue
            except ValueError:
                pass
            if a != b:
                print(f"  MISMATCH {code} {col}: csv={a!r} xlsx={b!r}")
                bad += 1
    return bad


def recalc():
    script = "/root/.claude/skills/synced/xlsx/scripts/recalc.py"
    if not os.path.exists(script):
        print("  (recalc.py not available — skipping formula check)")
        return None
    out = subprocess.run([sys.executable, script, FILLED, "120"],
                         capture_output=True, text=True, timeout=300)
    print("  recalc:", out.stdout.strip()[:400] or out.stderr.strip()[:400])
    return out.stdout


def read_summary():
    wb = load_workbook(FILLED, data_only=True)
    ws = wb["Live summary"]
    vals = {}
    for row in ws.iter_rows(min_col=2, max_col=5):
        k = row[0].value
        if isinstance(k, str) and row[1].value is not None:
            vals[k] = [c.value for c in row[1:]]
    return vals


def main():
    print(f"Filling workbook from {os.path.basename(SRC)} …")
    df = fill(SRC)
    print(f"  {len(df)} participants written")

    print("Round-trip check (xlsx -> analysis schema vs source CSV):")
    bad = compare(df)
    print(f"  {'PASS — every value matches' if bad == 0 else f'FAIL — {bad} mismatches'}")

    print("Recalculating built-in formulas:")
    recalc()
    print("Live summary values:")
    for k, v in read_summary().items():
        vv = [round(x, 4) if isinstance(x, float) else x for x in v if x is not None]
        if vv:
            print(f"  {k}: {vv}")

    print("\nRunning the analysis directly on the workbook:")
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "04_analyze.py"),
                    FILLED, "workbook_check"])
    os.remove(FILLED)
    print("\n(temporary filled copy deleted; the blank workbook is untouched)")


if __name__ == "__main__":
    main()
