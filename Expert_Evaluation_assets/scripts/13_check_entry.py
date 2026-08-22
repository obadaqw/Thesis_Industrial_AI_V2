#!/usr/bin/env python3
"""
13_check_entry.py — Check a hand-typed workbook before analysing it.

Run this the moment you finish typing, and again after your second pass. It
catches the mistakes hand entry actually produces — a row typed against the
wrong participant, a card position entered twice, a 6 where the scale stops at
5, a booklet you thought you had entered and hadn't.

It does NOT judge the responses. Blank answers are fine and expected; it only
reports them so you can confirm they match the paper.

Usage:  python3 13_check_entry.py <workbook.xlsx> [expected_n_participants]
Exit:   0 if nothing blocking was found, 1 otherwise.
"""

import sys
import pandas as pd
import numpy as np

CASE_ITEMS = ["c1", "c2", "c3", "c4", "c5"]
E = [f"e{i}" for i in range(1, 9)]
T = [f"t{i}" for i in range(1, 9)]
A = [f"a{i}" for i in range(1, 6)]

errors, warnings, notes = [], [], []


def err(m):
    errors.append(m)


def warn(m):
    warnings.append(m)


def note(m):
    notes.append(m)


def num(s):
    if isinstance(s, pd.DataFrame):
        return s.apply(pd.to_numeric, errors="coerce")
    return pd.to_numeric(s, errors="coerce")


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: 13_check_entry.py <workbook.xlsx> [expected_n]")
    path = sys.argv[1]
    expected_n = int(sys.argv[2]) if len(sys.argv) > 2 else None

    parts = pd.read_excel(path, sheet_name="Participants", dtype=object)
    cases = pd.read_excel(path, sheet_name="Cases", dtype=object)
    for d in (parts, cases):
        d.columns = [str(c).strip() for c in d.columns]

    code_ok = lambda s: s.astype(str).str.match(r"^P\d+$", na=False)
    parts = parts[code_ok(parts["participant_code"])].copy()
    cases = cases[code_ok(cases["participant_code"])].copy()

    # a participant "exists" if anything at all was typed for them
    typed = parts[E + T + A].notna().any(axis=1) | parts["role"].notna() \
        | parts["date"].notna()
    live = parts[typed].copy()
    codes = list(live["participant_code"])

    print(f"Workbook: {path}")
    print(f"Participants with data: {len(live)}")
    if expected_n is not None and len(live) != expected_n:
        err(f"Expected {expected_n} participants, found {len(live)}: "
            f"{', '.join(codes) if codes else '(none)'}")

    dup = live["participant_code"][live["participant_code"].duplicated()]
    if len(dup):
        err(f"Duplicate participant codes on Participants: {sorted(set(dup))}")

    # ── case rows ───────────────────────────────────────────────────────────
    cases["card_position"] = num(cases["card_position"])
    for it in CASE_ITEMS:
        cases[it] = num(cases[it])
    filled = cases[cases[CASE_ITEMS].notna().any(axis=1)
                   | cases["c6_would_act"].notna()].copy()
    print(f"Case rows with data:    {len(filled)}")

    orphan = set(filled["participant_code"]) - set(codes)
    if orphan:
        err(f"Case rows for participants with no Participants row: {sorted(orphan)}")
    missing = set(codes) - set(filled["participant_code"])
    if missing:
        err(f"Participants with no case rows at all: {sorted(missing)}")

    n_cards = int(filled["card_position"].max()) if len(filled) else 0
    for code, g in filled.groupby("participant_code"):
        pos = g["card_position"].dropna().astype(int)
        d = pos[pos.duplicated()]
        if len(d):
            err(f"{code}: card position entered more than once: {sorted(set(d))}")
        gaps = sorted(set(range(1, n_cards + 1)) - set(pos))
        if gaps:
            warn(f"{code}: no data for card position(s) {gaps} "
                 f"— correct only if that booklet really stopped early")
        bad = pos[(pos < 1) | (pos > n_cards)]
        if len(bad):
            err(f"{code}: card position out of range: {sorted(set(bad))}")

    # ── value ranges ────────────────────────────────────────────────────────
    for it in CASE_ITEMS:
        v = filled[it].dropna()
        bad = v[(v < 1) | (v > 5) | (v != v.round())]
        if len(bad):
            err(f"Cases.{it}: {len(bad)} value(s) outside 1–5 or not whole: "
                f"{sorted(set(bad))[:8]}")
    c6 = filled["c6_would_act"].dropna().astype(str).str.strip().str.lower()
    badc6 = sorted(set(c6) - {"yes", "no"})
    if badc6:
        err(f"Cases.c6_would_act: unexpected value(s) {badc6} — must be yes or no")

    for it in E + T + A:
        if it not in live.columns:
            err(f"Participants sheet has no column '{it}'")
            continue
        v = num(live[it]).dropna()
        bad = v[(v < 1) | (v > 5) | (v != v.round())]
        if len(bad):
            err(f"Participants.{it}: value(s) outside 1–5: {sorted(set(bad))[:8]}")

    # ── cross-checks against what the session log recorded ──────────────────
    if "cards_completed" in live.columns:
        for _, r in live.iterrows():
            stated = num(pd.Series([r["cards_completed"]])).iloc[0]
            actual = int((filled["participant_code"] == r["participant_code"]).sum())
            if pd.notna(stated) and int(stated) != actual:
                warn(f"{r['participant_code']}: cards_completed says {int(stated)} "
                     f"but {actual} case row(s) were entered")

    # ── completeness, reported not judged ───────────────────────────────────
    total_cells = len(filled) * len(CASE_ITEMS)
    blanks = int(filled[CASE_ITEMS].isna().sum().sum())
    if total_cells:
        note(f"Blank case ratings: {blanks} of {total_cells} "
             f"({blanks/total_cells*100:.1f}%) — check this matches the paper")
    if total_cells and blanks == 0:
        note("No blanks anywhere. Possible, but worth one glance back at the "
             "booklets — completely gapless paper is unusual.")

    ftext = filled["c7_what_instead"].dropna().astype(str).str.strip()
    ftext = ftext[ftext != ""]
    if len(ftext):
        note(f"C7 free text: {len(ftext)} entries, {ftext.nunique()} distinct")
        if ftext.nunique() == 1 and len(ftext) > 3:
            err("Every C7 entry is the same string — that is not transcription")
    for q in ("q1", "q2", "q3"):
        if q in live.columns:
            v = live[q].dropna().astype(str).str.strip()
            v = v[v != ""]
            if len(v):
                note(f"{q.upper()}: {len(v)} answers, {v.nunique()} distinct")
                if len(v) >= 6 and v.nunique() <= max(2, len(v) // 4):
                    err(f"{q.upper()}: only {v.nunique()} distinct answers across "
                        f"{len(v)} participants — free text should be near-unique")

    # ── flat rows, flagged not fixed ────────────────────────────────────────
    for code, g in filled.groupby("participant_code"):
        vals = g[CASE_ITEMS].values.astype(float)
        vals = vals[~np.isnan(vals).all(axis=1)]
        if len(vals) >= 5 and np.nanstd(vals) < 0.01:
            warn(f"{code}: gave the identical rating to every item on every card "
                 f"— check the booklet, then keep it if that is what they did")

    # ── report ──────────────────────────────────────────────────────────────
    print()
    for tag, items in (("BLOCKING", errors), ("CHECK", warnings), ("NOTE", notes)):
        for m in items:
            print(f"  [{tag}] {m}")
    print()
    if errors:
        print(f"{len(errors)} blocking problem(s). Fix these before analysing.")
        return 1
    if warnings:
        print(f"No blocking problems. {len(warnings)} thing(s) to eyeball against "
              f"the paper, then run:")
    else:
        print("Clean. Ready to analyse:")
    print(f"  python3 scripts/12_analyze_asrun.py {path} real")
    return 0


if __name__ == "__main__":
    sys.exit(main())
