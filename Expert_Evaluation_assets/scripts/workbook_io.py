#!/usr/bin/env python3
"""
workbook_io.py — Read EXPERT_EVALUATION_DATA_ENTRY.xlsx into the analysis schema.

The workbook stores responses in two long sheets because that is what is
comfortable to type from a paper booklet. The analysis expects one wide row per
participant. This module converts between them, so `04_analyze.py` accepts the
workbook directly:

    python3 scripts/04_analyze.py EXPERT_EVALUATION_DATA_ENTRY.xlsx real

It reads the typed cells only and recomputes every derived column in Python, so
it does not matter whether the workbook's own formulas have been recalculated.

Can also be run directly to produce the CSV:
    python3 scripts/workbook_io.py EXPERT_EVALUATION_DATA_ENTRY.xlsx out.csv
"""

import sys
import pandas as pd

PARTICIPANT_FIELDS = [
    "participant_code", "date", "booklet_version", "language_read", "role",
    "experience_band", "machines_band", "spc_familiarity", "prior_ai_use",
    *[f"e{i}" for i in range(1, 9)],
    *[f"t{i}" for i in range(1, 9)],
    *[f"a{i}" for i in range(1, 6)],
    "q1", "q2", "q3", "duration_min", "cards_completed",
    "noticed_repeat", "transcribed_open",
]
CASE_ITEMS = ["c1", "c2", "c3", "c4", "c5"]


# The booklet prints full English labels; the workbook dropdowns use short codes.
# Accept either, so a transcriber can type what is printed on the page.
LABEL_MAP = {
    "machine operator / setter": "operator", "machine operator": "operator",
    "setter": "operator",
    "process or production engineer": "process_engineer",
    "quality control engineer or manager": "qc_engineer",
    "plant or production manager": "plant_manager",
    "academic or researcher": "academic",
    "less than 3": "<3", "3 - 5": "3-5", "6 - 10": "6-10", "11 - 20": "11-20",
    "more than 20": ">20", "more than 40": ">40",
    "1 - 5": "1-5", "6 - 15": "6-15", "16 - 40": "16-40",
    "not applicable": "n/a", "none": "none", "not sure": "not_sure",
    "arabic": "ar", "english": "en",
}


def _clean(v):
    if v is None:
        return ""
    s = str(v).strip()
    if s.lower() in ("nan", "none", "nat"):
        return "" if s.lower() != "none" else s
    return s


def _norm(v):
    """Normalise a categorical answer: strip, collapse dashes/spaces, map labels."""
    s = _clean(v)
    if not s:
        return ""
    k = (s.lower().replace("–", "-").replace("—", "-")
         .replace("−", "-"))
    k = " ".join(k.split())
    k = k.replace("-", " - ") if "-" in k and " - " not in k else k
    k = " ".join(k.split())
    return LABEL_MAP.get(k, s)


CATEGORICAL = {"language_read", "role", "experience_band", "machines_band",
               "spc_familiarity", "prior_ai_use", "noticed_repeat",
               "transcribed_open"}


def read_workbook(path):
    """Return a DataFrame in the wide schema `04_analyze.py` expects."""
    parts = pd.read_excel(path, sheet_name="Participants", dtype=object)
    cases = pd.read_excel(path, sheet_name="Cases", dtype=object)

    parts.columns = [str(c).strip() for c in parts.columns]
    cases.columns = [str(c).strip() for c in cases.columns]

    missing = [f for f in PARTICIPANT_FIELDS if f not in parts.columns]
    if missing:
        raise ValueError("Participants sheet is missing columns: " + ", ".join(missing))
    for col in ("participant_code", "card_position", *CASE_ITEMS,
                "c6_would_act", "c7_what_instead"):
        if col not in cases.columns:
            raise ValueError(f"Cases sheet is missing column: {col}")

    # a participant counts as present only if a booklet version was recorded
    parts = parts[parts["booklet_version"].map(_clean) != ""].copy()
    if parts.empty:
        raise ValueError("No participants found — booklet_version is blank on every row.")

    n_cards = int(pd.to_numeric(cases["card_position"], errors="coerce").max())
    rows = []
    for _, p in parts.iterrows():
        code = _clean(p["participant_code"])
        row = {f: (_norm(p[f]) if f in CATEGORICAL else _clean(p[f]))
               for f in PARTICIPANT_FIELDS}
        row["booklet_version"] = _clean(p["booklet_version"]).upper()
        sub = cases[cases["participant_code"].map(_clean) == code]
        by_pos = {}
        for _, c in sub.iterrows():
            pos = pd.to_numeric(c["card_position"], errors="coerce")
            if pd.notna(pos):
                by_pos[int(pos)] = c
        for pos in range(1, n_cards + 1):
            c = by_pos.get(pos)
            for it in CASE_ITEMS:
                row[f"case{pos}_{it}"] = _clean(c[it]) if c is not None else ""
            row[f"case{pos}_c6"] = (_clean(c["c6_would_act"]).lower()
                                    if c is not None else "")
            row[f"case{pos}_c7"] = (_clean(c["c7_what_instead"])
                                    if c is not None else "")
        rows.append(row)

    df = pd.DataFrame(rows)
    header = PARTICIPANT_FIELDS[:9]
    for pos in range(1, n_cards + 1):
        header += [f"case{pos}_{it}" for it in CASE_ITEMS] + [f"case{pos}_c6",
                                                              f"case{pos}_c7"]
    header += PARTICIPANT_FIELDS[9:]
    return df[[c for c in header if c in df.columns]]


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: workbook_io.py <workbook.xlsx> [out.csv]")
    df = read_workbook(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) > 2 else "expert_eval_responses_REAL.csv"
    df.to_csv(out, index=False)
    print(f"{len(df)} participants -> {out}")


if __name__ == "__main__":
    main()
