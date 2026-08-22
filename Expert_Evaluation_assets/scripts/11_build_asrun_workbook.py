#!/usr/bin/env python3
"""
11_build_asrun_workbook.py — Data-entry workbook for the study AS ACTUALLY RUN.

The earlier workbook (08_build_entry_workbook.py) assumed the matched-pair design:
six verifier-confirmed cards against six matched unconfirmed ones, with the card
key baked in. That design was never administered.

This workbook makes no such assumption. It holds:

  * 12 case cards per participant, in whatever order they were handed over
  * a 'Card set' sheet where you record what each card actually was
  * an OPTIONAL verifier_status per card — fill it if you can recover it from
    your RCA output, leave it 'unknown' if you cannot

If verifier status is left unknown the analysis simply reports descriptives and
says so. If you can recover it, the same analysis adds the comparison and labels
it post hoc rather than designed — which is the honest description of a split
applied after the fact.

Usage:  python3 11_build_asrun_workbook.py [n_participant_rows] [n_cards]
Output: EXPERT_EVALUATION_DATA_ENTRY_ASRUN.xlsx
"""

import os
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N_ROWS = int(sys.argv[1]) if len(sys.argv) > 1 else 20
N_CARDS = int(sys.argv[2]) if len(sys.argv) > 2 else 12
OUTFILE = os.path.join(ROOT, "EXPERT_EVALUATION_DATA_ENTRY_ASRUN.xlsx")

FONT = "Arial"
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
LOCKED_FILL = PatternFill("solid", fgColor="EDEDED")
HDR_FILL = PatternFill("solid", fgColor="1F3864")
SUB_FILL = PatternFill("solid", fgColor="D9E2F3")
HDR_FONT = Font(name=FONT, bold=True, color="FFFFFF", size=10)
BODY = Font(name=FONT, size=10)
BOLD = Font(name=FONT, size=10, bold=True)
TITLE = Font(name=FONT, size=14, bold=True, color="1F3864")
NOTE = Font(name=FONT, size=9, italic=True, color="666666")
WARN = Font(name=FONT, size=9, italic=True, color="B3382C")
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

LIKERT = [f"e{i}" for i in range(1, 9)] + [f"t{i}" for i in range(1, 9)] + \
         [f"a{i}" for i in range(1, 6)]

PART_COLS = [
    ("participant_code", 16), ("date", 12), ("card_order", 12),
    ("language_read", 14), ("role", 22), ("experience_band", 16),
    ("machines_band", 15), ("spc_familiarity", 16), ("prior_ai_use", 13),
    *[(f"e{i}", 6) for i in range(1, 9)],
    *[(f"t{i}", 6) for i in range(1, 9)],
    *[(f"a{i}", 6) for i in range(1, 6)],
    ("q1", 38), ("q2", 38), ("q3", 38),
    ("duration_min", 13), ("cards_completed", 15), ("transcribed_open", 16),
]
PART_DERIVED = [("t1_rev", 8), ("t2_rev", 8), ("t3_rev", 8),
                ("trust_composite", 15), ("explanation_satisfaction", 22)]

CASE_COLS = [("participant_code", 16), ("card_position", 13),
             ("c1", 6), ("c2", 6), ("c3", 6), ("c4", 6), ("c5", 6),
             ("c6_would_act", 14), ("c7_what_instead", 42)]
CASE_DERIVED = [("card_label", 14), ("verifier_status", 15), ("mean_c1_c5", 12)]

LISTS = {
    "language_read": ["ar", "en"],
    "role": ["operator", "process_engineer", "qc_engineer", "plant_manager",
             "academic", "other"],
    "experience_band": ["<3", "3-5", "6-10", "11-20", ">20"],
    "machines_band": ["1-5", "6-15", "16-40", ">40", "n/a"],
    "spc_familiarity": ["none", "basic", "moderate", "advanced", "expert"],
    "prior_ai_use": ["yes", "no", "not_sure"],
    "transcribed_open": ["yes", "no"],
}


def style_header(ws, cols):
    for i, (name, width) in enumerate(cols, start=1):
        c = ws.cell(row=1, column=i, value=name)
        c.font = HDR_FONT
        c.fill = HDR_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[1].height = 30


def dv_list(ws, col, values, first, last, msg):
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"',
                        allow_blank=True, showDropDown=False)
    dv.errorTitle, dv.error = "Pick from the list", msg
    ws.add_data_validation(dv)
    dv.add(f"{col}{first}:{col}{last}")


def dv_likert(ws, col, first, last):
    dv = DataValidation(type="whole", operator="between", formula1=1, formula2=5,
                        allow_blank=True)
    dv.errorTitle = "Likert scale"
    dv.error = "Whole number 1-5, or blank if the participant did not answer."
    ws.add_data_validation(dv)
    dv.add(f"{col}{first}:{col}{last}")


def build_start(wb):
    ws = wb.create_sheet("Start here", 0)
    ws.sheet_view.showGridLines = False
    for col, w in zip("ABCDEFGH", (3, 24, 14, 14, 14, 14, 14, 34)):
        ws.column_dimensions[col].width = w

    lines = [
        (2, "Expert Evaluation — Data Entry (study as run)", TITLE),
        (3, "Type the completed paper booklets into this file. It assumes nothing about "
            "how the cases were chosen.", NOTE),
        (5, "Order of work", BOLD),
        (6, "1.  Fill the 'Card set' sheet first — one row per card position, saying what "
            "that card actually was.", BODY),
        (7, "2.  Fill 'Participants' — one row per person: background, Parts 3-5, Part 6, "
            "session details.", BODY),
        (8, f"3.  Fill 'Cases' — {N_CARDS} rows per person, one per card, in the order the "
            "cards were handed over.", BODY),
        (9, "4.  Run:  python3 scripts/12_analyze_asrun.py "
            "EXPERT_EVALUATION_DATA_ENTRY_ASRUN.xlsx real", BODY),
        (11, "Rules", BOLD),
        (12, "•  Leave a cell BLANK where the participant did not answer. Never 0, never "
             "'n/a', never a guess.", BODY),
        (13, "•  participant_code must match exactly across the two sheets.", BODY),
        (14, "•  card_position is the order cards were handed over, 1 to "
             f"{N_CARDS} — not any number printed on the card.", BODY),
        (15, "•  T1, T2, T3 are DISTRUST items. Enter what was ticked; reversal is automatic.", BODY),
        (16, "•  Free text goes in the language the participant wrote it. Translate later, "
             "only for quotation.", BODY),
        (17, "•  Enter everything once, then check a second time on a different day.", BODY),
        (19, "About verifier status", BOLD),
        (20, "The 'Card set' sheet has an optional verifier_status column. Fill it only if "
             "you can establish, from your RCA output, whether the independent verifier "
             "confirmed each card's recommendation.", BODY),
        (21, "Leave it 'unknown' if you cannot. The analysis then reports descriptives and "
             "states that the comparison was not available — which is accurate and "
             "perfectly reportable.", BODY),
        (22, "If you can fill it, the comparison is reported as POST HOC, because the cards "
             "were not selected or matched on that basis. Do not describe it as a designed "
             "comparison.", WARN),
    ]
    for r, text, font in lines:
        ws.cell(row=r, column=2, value=text).font = font

    ws.cell(row=24, column=2, value="Cell colours").font = BOLD
    ws.cell(row=25, column=2).fill = INPUT_FILL
    ws.cell(row=25, column=2).border = BOX
    ws.cell(row=25, column=3, value="Type into these").font = BODY
    ws.cell(row=26, column=2).fill = LOCKED_FILL
    ws.cell(row=26, column=2).border = BOX
    ws.cell(row=26, column=3, value="Formula — do not overwrite").font = BODY

    ws.cell(row=28, column=2, value="Example — the format, not data to enter").font = BOLD
    hdr = ["participant_code", "card_position", "c1", "c2", "c3", "c4", "c5", "c6_would_act"]
    val = ["P01", 1, 4, 4, 3, 2, 3, "no"]
    for i, (h, v) in enumerate(zip(hdr, val)):
        a = ws.cell(row=29, column=2 + i, value=h)
        a.font = Font(name=FONT, size=9, bold=True, color="1F3864")
        a.fill, a.border = SUB_FILL, BOX
        b = ws.cell(row=30, column=2 + i, value=v)
        b.font, b.border = BODY, BOX


def build_card_set(wb):
    ws = wb.create_sheet("Card set")
    cols = [("card_position", 14), ("card_label", 22), ("source_index", 14),
            ("true_class", 14), ("verifier_status", 16), ("notes", 46)]
    style_header(ws, cols)
    for pos in range(1, N_CARDS + 1):
        r = pos + 1
        ws.cell(row=r, column=1, value=pos).font = BODY
        for i in range(1, 7):
            c = ws.cell(row=r, column=i)
            c.fill, c.font, c.border = INPUT_FILL, BODY, BOX
        ws.cell(row=r, column=5, value="unknown").font = BODY
    dv_list(ws, "E", ["confirmed", "unconfirmed", "unknown"], 2, N_CARDS + 1,
            "confirmed, unconfirmed, or unknown")
    r = N_CARDS + 3
    ws.cell(row=r, column=1, value=(
        "One row per card position, in the order cards were handed to participants. "
        "card_label is whatever identifies the card on paper (e.g. 'Case 3'). "
        "source_index is the test-split index it came from, if you know it — that is what "
        "lets you look up verifier_status in your RCA output later. "
        "Leave verifier_status as 'unknown' unless you can establish it from that output.")
    ).font = NOTE
    ws.cell(row=r + 2, column=1, value=(
        "If every card carries the same verifier_status, say so plainly in §4.8 — "
        "'all twelve recommendations shown were unconfirmed by the independent verifier' "
        "is a strong and reportable statement, not a missing comparison.")).font = WARN


def build_participants(wb):
    ws = wb.create_sheet("Participants")
    style_header(ws, PART_COLS + PART_DERIVED)
    ws.freeze_panes = "B2"
    n = len(PART_COLS)
    L = {c[0]: get_column_letter(i + 1) for i, c in enumerate(PART_COLS)}
    D = {c[0]: get_column_letter(n + 1 + j) for j, c in enumerate(PART_DERIVED)}
    first, last = 2, N_ROWS + 1

    for r in range(first, last + 1):
        ws.cell(row=r, column=1, value=f"P{r-1:02d}").font = BODY
        for i in range(1, n + 1):
            c = ws.cell(row=r, column=i)
            c.fill, c.font, c.border = INPUT_FILL, BODY, BOX
        for j in range(len(PART_DERIVED)):
            c = ws.cell(row=r, column=n + 1 + j)
            c.fill, c.font, c.border = LOCKED_FILL, BODY, BOX
        ws[f"{D['t1_rev']}{r}"] = f'=IF({L["t1"]}{r}="","",6-{L["t1"]}{r})'
        ws[f"{D['t2_rev']}{r}"] = f'=IF({L["t2"]}{r}="","",6-{L["t2"]}{r})'
        ws[f"{D['t3_rev']}{r}"] = f'=IF({L["t3"]}{r}="","",6-{L["t3"]}{r})'
        ws[f"{D['trust_composite']}{r}"] = (
            f'=IFERROR(AVERAGE({D["t1_rev"]}{r},{D["t2_rev"]}{r},{D["t3_rev"]}{r},'
            f'{L["t4"]}{r},{L["t5"]}{r},{L["t6"]}{r},{L["t7"]}{r}),"")')
        ws[f"{D['explanation_satisfaction']}{r}"] = (
            f'=IFERROR(AVERAGE({L["e1"]}{r}:{L["e8"]}{r}),"")')

    for f, vals in LISTS.items():
        dv_list(ws, L[f], vals, first, last, "Use one of: " + ", ".join(vals))
    for it in LIKERT:
        dv_likert(ws, L[it], first, last)

    ws.cell(row=last + 2, column=1, value=(
        "card_order: fill only if different participants received different card orders "
        "(e.g. A/B/C). Leave blank if everyone saw the same order. "
        "trust_composite excludes t8 (familiarity), which is not part of the trust "
        "construct in the Jian et al. scale.")).font = NOTE
    return ws


def build_cases(wb):
    ws = wb.create_sheet("Cases")
    style_header(ws, CASE_COLS + CASE_DERIVED)
    ws.freeze_panes = "C2"
    n = len(CASE_COLS)
    L = {c[0]: get_column_letter(i + 1) for i, c in enumerate(CASE_COLS)}
    D = {c[0]: get_column_letter(n + 1 + j) for j, c in enumerate(CASE_DERIVED)}

    r = 2
    for p in range(1, N_ROWS + 1):
        for pos in range(1, N_CARDS + 1):
            ws.cell(row=r, column=1, value=f"P{p:02d}").font = BODY
            ws.cell(row=r, column=2, value=pos).font = BODY
            for i in range(1, n + 1):
                c = ws.cell(row=r, column=i)
                c.fill, c.font, c.border = INPUT_FILL, BODY, BOX
            for j in range(len(CASE_DERIVED)):
                c = ws.cell(row=r, column=n + 1 + j)
                c.fill, c.font, c.border = LOCKED_FILL, BODY, BOX
            cp = f"{L['card_position']}{r}"
            ws[f"{D['card_label']}{r}"] = (
                f"=IFERROR(INDEX('Card set'!$B$2:$B${N_CARDS+1},{cp}),\"\")")
            ws[f"{D['verifier_status']}{r}"] = (
                f"=IFERROR(INDEX('Card set'!$E$2:$E${N_CARDS+1},{cp}),\"\")")
            ws[f"{D['mean_c1_c5']}{r}"] = (
                f'=IFERROR(AVERAGE({L["c1"]}{r}:{L["c5"]}{r}),"")')
            r += 1
    last = r - 1
    for it in ("c1", "c2", "c3", "c4", "c5"):
        dv_likert(ws, L[it], 2, last)
    dv_list(ws, L["c6_would_act"], ["yes", "no"], 2, last, "yes or no, or blank")
    ws.cell(row=last + 2, column=1, value=(
        f"{N_CARDS} rows per participant, pre-filled for {N_ROWS} participants. "
        "Leave unused rows blank — the analysis ignores them.")).font = NOTE
    return ws, last


def build_summary(wb, case_last):
    ws = wb.create_sheet("Live summary")
    ws.sheet_view.showGridLines = False
    for col, w in zip("ABCDE", (3, 46, 15, 15, 15)):
        ws.column_dimensions[col].width = w
    S, E = 2, case_last
    mc = f"Cases!$L${S}:$L${E}"
    c6 = f"Cases!$H${S}:$H${E}"
    pos = f"Cases!$B${S}:$B${E}"

    ws["B2"] = "Live summary"
    ws["B2"].font = TITLE
    ws["B3"] = ("A sanity check while typing. The reportable analysis comes from "
                "scripts/12_analyze_asrun.py.")
    ws["B3"].font = NOTE

    def hdr(row, text):
        c = ws.cell(row=row, column=2, value=text)
        c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
        c.fill = HDR_FILL
        for k in range(3, 6):
            ws.cell(row=row, column=k).fill = HDR_FILL
        return row + 1

    r = hdr(5, "Coverage")
    ws.cell(row=r, column=2, value="Participants entered").font = BODY
    ws.cell(row=r, column=3,
            value=f'=COUNTA(Participants!$B$2:$B${N_ROWS+1})').font = BOLD
    r += 1
    ws.cell(row=r, column=2, value="Case responses entered").font = BODY
    ws.cell(row=r, column=3, value=f'=COUNT({mc})').font = BOLD

    r = hdr(r + 2, 'C6 — "I would act on this on the shop floor"')
    ws.cell(row=r, column=2, value="Answered yes").font = BODY
    ws.cell(row=r, column=3, value=f'=COUNTIF({c6},"yes")').font = BODY
    r += 1
    ws.cell(row=r, column=2, value="Answered at all").font = BODY
    ws.cell(row=r, column=3, value=f'=COUNTIF({c6},"<>")').font = BODY
    r += 1
    ws.cell(row=r, column=2, value="Proportion who would act").font = BOLD
    ws.cell(row=r, column=3, value=f'=IFERROR(C{r-2}/C{r-1},"")').font = BOLD
    ws[f"C{r}"].number_format = "0.0%"
    r += 1
    ws.cell(row=r, column=2, value=(
        "This is the headline number of the sub-study: the share of the system's "
        "corrective recommendations that experienced practitioners would act on.")).font = NOTE

    r = hdr(r + 2, "Mean C1-C5 by card")
    ws.cell(row=r, column=2, value="card position").font = BOLD
    ws.cell(row=r, column=3, value="mean").font = BOLD
    ws.cell(row=r, column=4, value="n").font = BOLD
    ws.cell(row=r, column=5, value="would act").font = BOLD
    for k in range(1, N_CARDS + 1):
        r += 1
        ws.cell(row=r, column=2, value=k).font = BODY
        ws.cell(row=r, column=3, value=f'=IFERROR(AVERAGEIFS({mc},{pos},{k}),"")').font = BODY
        ws.cell(row=r, column=4, value=f'=COUNTIFS({pos},{k},{mc},"<>")').font = BODY
        ws.cell(row=r, column=5,
                value=f'=IFERROR(COUNTIFS({pos},{k},{c6},"yes")/'
                      f'COUNTIFS({pos},{k},{c6},"<>"),"")').font = BODY
        ws[f"C{r}"].number_format = "0.00"
        ws[f"E{r}"].number_format = "0.0%"

    # derive the column letters rather than hardcoding them
    base = len(PART_COLS)
    dcol = {name: get_column_letter(base + 1 + j)
            for j, (name, _) in enumerate(PART_DERIVED)}
    t8col = get_column_letter([c[0] for c in PART_COLS].index("t8") + 1)

    r = hdr(r + 2, "Scales")
    ws.cell(row=r, column=2, value="Explanation satisfaction (E1-E8)").font = BODY
    ws.cell(row=r, column=3, value=(
        f'=IFERROR(AVERAGE(Participants!${dcol["explanation_satisfaction"]}$2:'
        f'${dcol["explanation_satisfaction"]}${N_ROWS+1}),"")')).font = BOLD
    ws[f"C{r}"].number_format = "0.00"
    r += 1
    ws.cell(row=r, column=2, value="Trust composite (T1-T7, distrust reversed)").font = BODY
    ws.cell(row=r, column=3, value=(
        f'=IFERROR(AVERAGE(Participants!${dcol["trust_composite"]}$2:'
        f'${dcol["trust_composite"]}${N_ROWS+1}),"")')).font = BOLD
    ws[f"C{r}"].number_format = "0.00"
    r += 1
    ws.cell(row=r, column=2,
            value="Familiarity (T8) — reported separately, never in the composite").font = BODY
    ws.cell(row=r, column=3, value=(
        f'=IFERROR(AVERAGE(Participants!${t8col}$2:${t8col}${N_ROWS+1}),"")')).font = BODY
    ws[f"C{r}"].number_format = "0.00"


def main():
    wb = Workbook()
    wb.remove(wb.active)
    build_start(wb)
    build_card_set(wb)
    build_participants(wb)
    _, case_last = build_cases(wb)
    build_summary(wb, case_last)
    wb.save(OUTFILE)
    print("wrote", OUTFILE)
    print(f"  {N_ROWS} participant rows, {N_CARDS} cards each "
          f"({N_ROWS*N_CARDS} case rows)")


if __name__ == "__main__":
    main()
