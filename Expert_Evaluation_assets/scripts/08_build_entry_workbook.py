#!/usr/bin/env python3
"""
08_build_entry_workbook.py — Build the single data-entry workbook.

One file to fill in from the paper booklets. Five sheets:

  Start here   instructions, legend, worked example
  Participants one row per participant: background, E/T/A blocks, open questions
  Cases        one row per (participant, card): C1-C5, C6, C7 — 12 rows each
  Card key     which card sat in which position in each booklet version
  Live summary formulas that compute the headline numbers as you type

Yellow cells are typed. Everything else is a formula — do not overwrite them.

Usage:  python3 08_build_entry_workbook.py [n_participant_rows]
Output: EXPERT_EVALUATION_DATA_ENTRY.xlsx  (in the package root)
"""

import json
import os
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(os.path.join(ROOT, "data", "cases_master.json")))
VERSIONS = M["booklet_versions"]
BY_UID = {c["uid"]: c for c in M["cards"]}
N_CARDS = len(next(iter(VERSIONS.values())))
N_ROWS = int(sys.argv[1]) if len(sys.argv) > 1 else 16

OUTFILE = os.path.join(ROOT, "EXPERT_EVALUATION_DATA_ENTRY.xlsx")

FONT = "Arial"
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")      # yellow = type here
LOCKED_FILL = PatternFill("solid", fgColor="EDEDED")     # grey = formula
HDR_FILL = PatternFill("solid", fgColor="1F3864")
SUB_FILL = PatternFill("solid", fgColor="D9E2F3")
HDR_FONT = Font(name=FONT, bold=True, color="FFFFFF", size=10)
BODY = Font(name=FONT, size=10)
BOLD = Font(name=FONT, size=10, bold=True)
TITLE = Font(name=FONT, size=14, bold=True, color="1F3864")
NOTE = Font(name=FONT, size=9, italic=True, color="666666")
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

LIKERT = ["e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8",
          "t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8",
          "a1", "a2", "a3", "a4", "a5"]

PART_COLS = [
    ("participant_code", 16, "P01, P02 … sequential, no link to identity"),
    ("date", 12, "Session date, YYYY-MM-DD"),
    ("booklet_version", 15, "A, B or C — from the booklet cover"),
    ("language_read", 14, "Which column they actually read"),
    ("role", 20, "Part 1 Q1"),
    ("experience_band", 16, "Part 1 Q2"),
    ("machines_band", 15, "Part 1 Q3"),
    ("spc_familiarity", 16, "Part 1 Q4"),
    ("prior_ai_use", 13, "Part 1 Q5"),
    ("e1", 6, "Part 3 — explanations help me understand"),
    ("e2", 6, "Part 3 — explanations are satisfying"),
    ("e3", 6, "Part 3 — sufficient detail"),
    ("e4", 6, "Part 3 — sufficiently complete"),
    ("e5", 6, "Part 3 — tells me how to use the output"),
    ("e6", 6, "Part 3 — useful for my work"),
    ("e7", 6, "Part 3 — shows how accurate the system is"),
    ("e8", 6, "Part 3 — lets me judge when to trust it"),
    ("t1", 6, "Part 4 — system is DECEPTIVE (reverse-scored)"),
    ("t2", 6, "Part 4 — I am SUSPICIOUS (reverse-scored)"),
    ("t3", 6, "Part 4 — I am WARY (reverse-scored)"),
    ("t4", 6, "Part 4 — reliable"),
    ("t5", 6, "Part 4 — dependable"),
    ("t6", 6, "Part 4 — I can trust it"),
    ("t7", 6, "Part 4 — performs competently"),
    ("t8", 6, "Part 4 — familiar with this kind of system (NOT part of the trust score)"),
    ("a1", 6, "Part 5 — would improve quality control"),
    ("a2", 6, "Part 5 — easy to learn"),
    ("a3", 6, "Part 5 — would use it"),
    ("a4", 6, "Part 5 — organisation has the capacity"),
    ("a5", 6, "Part 5 — operators would accept it"),
    ("q1", 40, "Part 6 Q1 — what would prevent you trusting it"),
    ("q2", 40, "Part 6 Q2 — which parameters do you adjust most"),
    ("q3", 40, "Part 6 Q3 — any recommendations obviously wrong"),
    ("duration_min", 13, "From the session log sheet"),
    ("cards_completed", 15, f"How many of the {N_CARDS} cards they finished"),
    ("noticed_repeat", 14, "Session log"),
    ("transcribed_open", 16, "Were Q1-Q3 written by the researcher?"),
]
DERIVED = [("t1_rev", 8), ("t2_rev", 8), ("t3_rev", 8),
           ("trust_composite", 15), ("explanation_satisfaction", 22)]

CASE_COLS = [("participant_code", 16), ("card_position", 13),
             ("c1", 6), ("c2", 6), ("c3", 6), ("c4", 6), ("c5", 6),
             ("c6_would_act", 14), ("c7_what_instead", 44)]
CASE_DERIVED = [("booklet_version", 15), ("card_uid", 10),
                ("verifier_status", 15), ("pair", 6), ("mean_c1_c5", 12)]

LISTS = {
    "language_read": ["ar", "en"],
    "role": ["process_engineer", "qc_engineer", "operator", "plant_manager",
             "academic", "other"],
    "experience_band": ["<3", "3-5", "6-10", "11-20", ">20"],
    "machines_band": ["1-5", "6-15", "16-40", ">40", "n/a"],
    "spc_familiarity": ["none", "basic", "moderate", "advanced", "expert"],
    "prior_ai_use": ["yes", "no", "not_sure"],
    "booklet_version": ["A", "B", "C"],
    "noticed_repeat": ["yes", "no"],
    "transcribed_open": ["yes", "no"],
    "c6_would_act": ["yes", "no"],
}


def style_header(ws, cols, row=1):
    for i, (name, width, *_) in enumerate(cols, start=1):
        c = ws.cell(row=row, column=i, value=name)
        c.font = HDR_FONT
        c.fill = HDR_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[row].height = 30


def add_validation(ws, col_letter, values, first, last, title, msg):
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"',
                        allow_blank=True, showDropDown=False)
    dv.error = msg
    dv.errorTitle = title
    ws.add_data_validation(dv)
    dv.add(f"{col_letter}{first}:{col_letter}{last}")


def likert_validation(ws, col_letter, first, last):
    dv = DataValidation(type="whole", operator="between", formula1=1, formula2=5,
                        allow_blank=True)
    dv.errorTitle = "Likert scale"
    dv.error = "Enter a whole number from 1 to 5, or leave blank if unanswered."
    ws.add_data_validation(dv)
    dv.add(f"{col_letter}{first}:{col_letter}{last}")


# ─────────────────────────────────────────────────────────────────────────────
def build_instructions(wb):
    ws = wb.create_sheet("Start here", 0)
    ws.sheet_view.showGridLines = False
    for col, w in zip("ABCDEFG", (3, 26, 15, 15, 15, 15, 44)):
        ws.column_dimensions[col].width = w

    rows = [
        ("B2", "Expert Evaluation — Data Entry", TITLE),
        ("B3", "Fill this one file from the sealed paper booklets. Nothing else is needed to produce the results.", NOTE),
        ("B5", "How to use it", BOLD),
        ("B6", "1.", BODY), ("C6", "Type one row per participant on the 'Participants' sheet — background, Parts 3-5, Part 6.", BODY),
        ("B7", "2.", BODY), ("C7", f"Type {N_CARDS} rows per participant on the 'Cases' sheet — one per case card, in booklet order.", BODY),
        ("B8", "3.", BODY), ("C8", "Watch 'Live summary' fill in as you go. It is a sanity check, not the final analysis.", BODY),
        ("B9", "4.", BODY), ("C9", "When entry is complete, run:   python3 scripts/04_analyze.py EXPERT_EVALUATION_DATA_ENTRY.xlsx real", BODY),
        ("B11", "Cell colours", BOLD),
        ("B12", "", None), ("C12", "Type into these", BODY),
        ("B13", "", None), ("C13", "Formula — do not overwrite", BODY),
        ("B15", "Rules that matter", BOLD),
        ("B16", "•", BODY), ("C16", "Leave a cell BLANK if the participant did not answer it. Never enter 0, 'n/a' or a guess — blank is a valid, analysable answer.", BODY),
        ("B17", "•", BODY), ("C17", "participant_code must match exactly between the two sheets (P01 on both, not P1 on one).", BODY),
        ("B18", "•", BODY), ("C18", "card_position is the order the cards were handed over, 1 to " + str(N_CARDS) + " — not the case number printed on the card.", BODY),
        ("B19", "•", BODY), ("C19", "Enter free text in the language the participant wrote it in. Translate later, only for quotation.", BODY),
        ("B20", "•", BODY), ("C20", "T1, T2 and T3 are DISTRUST items. Enter what the participant ticked; the reversal is done for you.", BODY),
        ("B21", "•", BODY), ("C21", "Enter from the paper, then check a second time on a different day. Two passes catch what one does not.", BODY),
        ("B23", "Worked example — this is the format, do not type it into the sheets", BOLD),
    ]
    for ref, val, font in rows:
        ws[ref] = val
        if font:
            ws[ref].font = font
    ws["B12"].fill = INPUT_FILL
    ws["B12"].border = BOX
    ws["B13"].fill = LOCKED_FILL
    ws["B13"].border = BOX

    ex_hdr = ["participant_code", "date", "booklet_version", "language_read", "role", "…", "e1"]
    ex_val = ["P01", "2026-10-05", "A", "ar", "process_engineer", "…", 4]
    for i, (h, v) in enumerate(zip(ex_hdr, ex_val)):
        hc = ws.cell(row=24, column=2 + i, value=h)
        hc.font = Font(name=FONT, size=9, bold=True, color="1F3864")
        hc.fill = SUB_FILL
        hc.border = BOX
        vc = ws.cell(row=25, column=2 + i, value=v)
        vc.font = BODY
        vc.border = BOX

    ex_hdr2 = ["participant_code", "card_position", "c1", "c2", "c3", "c4", "c5", "c6_would_act"]
    ex_val2 = ["P01", 1, 4, 4, 3, 2, 3, "no"]
    for i, (h, v) in enumerate(zip(ex_hdr2, ex_val2)):
        hc = ws.cell(row=27, column=2 + i, value=h)
        hc.font = Font(name=FONT, size=9, bold=True, color="1F3864")
        hc.fill = SUB_FILL
        hc.border = BOX
        vc = ws.cell(row=28, column=2 + i, value=v)
        vc.font = BODY
        vc.border = BOX

    ws["B30"] = ("Blinding note: the 'Card key' sheet reveals which recommendations the verifier "
                 "confirmed. It is needed for the analysis and is harmless now — but it must never "
                 "be open on a screen during a session.")
    ws["B30"].font = Font(name=FONT, size=9, italic=True, color="B3382C")
    ws.merge_cells("B30:G31")
    ws["B30"].alignment = Alignment(wrap_text=True, vertical="top")
    return ws


def build_participants(wb):
    ws = wb.create_sheet("Participants")
    style_header(ws, PART_COLS + [(n, w) for n, w in DERIVED])
    ws.freeze_panes = "B2"
    first, last = 2, N_ROWS + 1
    ncols = len(PART_COLS)

    for r in range(first, last + 1):
        ws.cell(row=r, column=1, value=f"P{r-1:02d}").font = BODY
        for i in range(1, ncols + 1):
            c = ws.cell(row=r, column=i)
            c.fill = INPUT_FILL
            c.font = BODY
            c.border = BOX
        # derived
        for j, (name, _) in enumerate(DERIVED):
            col = ncols + 1 + j
            c = ws.cell(row=r, column=col)
            c.fill = LOCKED_FILL
            c.font = BODY
            c.border = BOX
        t1, t2, t3 = (get_column_letter(PART_COLS.index((n, 6, d)) + 1)
                      for n, d in (("t1", "Part 4 — system is DECEPTIVE (reverse-scored)"),
                                   ("t2", "Part 4 — I am SUSPICIOUS (reverse-scored)"),
                                   ("t3", "Part 4 — I am WARY (reverse-scored)")))
        names = [c[0] for c in PART_COLS]
        L = {n: get_column_letter(i + 1) for i, n in enumerate(names)}
        D = {n: get_column_letter(ncols + 1 + j) for j, (n, _) in enumerate(DERIVED)}
        ws[f"{D['t1_rev']}{r}"] = f'=IF({L["t1"]}{r}="","",6-{L["t1"]}{r})'
        ws[f"{D['t2_rev']}{r}"] = f'=IF({L["t2"]}{r}="","",6-{L["t2"]}{r})'
        ws[f"{D['t3_rev']}{r}"] = f'=IF({L["t3"]}{r}="","",6-{L["t3"]}{r})'
        ws[f"{D['trust_composite']}{r}"] = (
            f'=IFERROR(AVERAGE({D["t1_rev"]}{r},{D["t2_rev"]}{r},{D["t3_rev"]}{r},'
            f'{L["t4"]}{r},{L["t5"]}{r},{L["t6"]}{r},{L["t7"]}{r}),"")')
        ws[f"{D['explanation_satisfaction']}{r}"] = (
            f'=IFERROR(AVERAGE({L["e1"]}{r}:{L["e8"]}{r}),"")')

    names = [c[0] for c in PART_COLS]
    L = {n: get_column_letter(i + 1) for i, n in enumerate(names)}
    for field, vals in LISTS.items():
        if field in L:
            add_validation(ws, L[field], vals, first, last, "Pick from the list",
                           "Use one of: " + ", ".join(vals))
    for it in LIKERT:
        likert_validation(ws, L[it], first, last)

    note = ws.cell(row=last + 2, column=1,
                   value=("Leave blank where the participant did not answer. "
                          "t1_rev / t2_rev / t3_rev reverse the three distrust items; "
                          "trust_composite excludes t8 (familiarity), which is not part of "
                          "the trust construct in the Jian et al. scale."))
    note.font = NOTE
    return ws


def build_cases(wb):
    ws = wb.create_sheet("Cases")
    style_header(ws, CASE_COLS + [(n, w) for n, w in CASE_DERIVED])
    ws.freeze_panes = "C2"
    ncols = len(CASE_COLS)
    names = [c[0] for c in CASE_COLS]
    L = {n: get_column_letter(i + 1) for i, n in enumerate(names)}
    D = {n: get_column_letter(ncols + 1 + j) for j, (n, _) in enumerate(CASE_DERIVED)}

    r = 2
    for p in range(1, N_ROWS + 1):
        for pos in range(1, N_CARDS + 1):
            ws.cell(row=r, column=1, value=f"P{p:02d}").font = BODY
            ws.cell(row=r, column=2, value=pos).font = BODY
            for i in range(1, ncols + 1):
                c = ws.cell(row=r, column=i)
                c.fill = INPUT_FILL
                c.font = BODY
                c.border = BOX
            for j, (n, _) in enumerate(CASE_DERIVED):
                c = ws.cell(row=r, column=ncols + 1 + j)
                c.fill = LOCKED_FILL
                c.font = BODY
                c.border = BOX
            pc, cp = f"{L['participant_code']}{r}", f"{L['card_position']}{r}"
            ws[f"{D['booklet_version']}{r}"] = (
                f'=IFERROR(INDEX(Participants!$C$2:$C${N_ROWS+1},'
                f'MATCH({pc},Participants!$A$2:$A${N_ROWS+1},0)),"")')
            ws[f"{D['card_uid']}{r}"] = (
                f'=IFERROR(INDEX(\'Card key\'!$B$2:$D${N_CARDS+1},{cp},'
                f'MATCH({D["booklet_version"]}{r},\'Card key\'!$B$1:$D$1,0)),"")')
            ws[f"{D['verifier_status']}{r}"] = (
                f'=IF({D["card_uid"]}{r}="","",'
                f'IF(LEFT({D["card_uid"]}{r},1)="C","confirmed","unconfirmed"))')
            ws[f"{D['pair']}{r}"] = (
                f'=IF({D["card_uid"]}{r}="","",VALUE(MID({D["card_uid"]}{r},2,2)))')
            ws[f"{D['mean_c1_c5']}{r}"] = (
                f'=IFERROR(AVERAGE({L["c1"]}{r}:{L["c5"]}{r}),"")')
            r += 1

    last = r - 1
    for it in ("c1", "c2", "c3", "c4", "c5"):
        likert_validation(ws, L[it], 2, last)
    add_validation(ws, L["c6_would_act"], ["yes", "no"], 2, last,
                   "Yes or no", "C6 must be yes or no, or blank if unanswered.")

    note = ws.cell(row=last + 2, column=1,
                   value=(f"{N_CARDS} rows per participant, pre-filled. Delete the rows of any "
                          "participant code you did not use — or leave them blank, which the "
                          "analysis ignores. card_position is the order cards were handed over."))
    note.font = NOTE
    return ws, last


def build_card_key(wb):
    ws = wb.create_sheet("Card key")
    ws["A1"] = "position"
    for i, v in enumerate("ABC", start=2):
        ws.cell(row=1, column=i, value=v)
    for c in range(1, 8):
        h = ws.cell(row=1, column=c)
        h.font = HDR_FONT
        h.fill = HDR_FILL
        h.alignment = Alignment(horizontal="center")
        h.border = BOX
    ws.cell(row=1, column=5, value="uid")
    ws.cell(row=1, column=6, value="verifier_status")
    ws.cell(row=1, column=7, value="pair")

    for pos in range(1, N_CARDS + 1):
        ws.cell(row=pos + 1, column=1, value=pos).font = BODY
        for i, v in enumerate("ABC", start=2):
            c = ws.cell(row=pos + 1, column=i, value=VERSIONS[v][pos - 1])
            c.font = BODY
            c.border = BOX
            c.alignment = Alignment(horizontal="center")
    for i, (uid, card) in enumerate(sorted(BY_UID.items()), start=2):
        ws.cell(row=i, column=5, value=uid).font = BODY
        ws.cell(row=i, column=6, value=card["status"]).font = BODY
        ws.cell(row=i, column=7, value=card["pair"]).font = BODY
    for col, w in (("A", 10), ("B", 8), ("C", 8), ("D", 8), ("E", 8), ("F", 16), ("G", 7)):
        ws.column_dimensions[col].width = w
    ws["A" + str(N_CARDS + 3)] = (
        "Generated from data/cases_master.json. Rebuild the workbook if the card set changes.")
    ws["A" + str(N_CARDS + 3)].font = NOTE
    return ws


def build_summary(wb, case_last):
    ws = wb.create_sheet("Live summary")
    ws.sheet_view.showGridLines = False
    for col, w in zip("ABCDE", (3, 46, 16, 16, 16)):
        ws.column_dimensions[col].width = w

    S, E = 2, case_last
    st = f"Cases!$L${S}:$L${E}"          # verifier_status
    mc = f"Cases!$N${S}:$N${E}"          # mean_c1_c5
    c6 = f"Cases!$H${S}:$H${E}"          # c6
    pr = f"Cases!$M${S}:$M${E}"          # pair

    ws["B2"] = "Live summary"
    ws["B2"].font = TITLE
    ws["B3"] = ("Updates as you type. A sanity check while entering data — the reportable "
                "analysis comes from scripts/04_analyze.py. These means pool every case "
                "response equally; the script averages within each participant first, so the "
                "two can differ in the second decimal when participants completed different "
                "numbers of cards. Both are correct; the script's is the one to report.")
    ws["B3"].font = NOTE
    ws.merge_cells("B3:E4")
    ws["B3"].alignment = Alignment(wrap_text=True, vertical="top")

    def hdr(row, text):
        c = ws.cell(row=row, column=2, value=text)
        c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
        c.fill = HDR_FILL
        for k in range(3, 6):
            ws.cell(row=row, column=k).fill = HDR_FILL
        return row + 1

    r = hdr(5, "Coverage")
    ws.cell(row=r, column=2, value="Participants with any data entered").font = BODY
    ws.cell(row=r, column=3, value=f'=COUNTA(Participants!$B$2:$B${N_ROWS+1})').font = BOLD
    r += 1
    ws.cell(row=r, column=2, value="Case responses entered").font = BODY
    ws.cell(row=r, column=3, value=f'=COUNT({mc})').font = BOLD
    r += 1
    ws.cell(row=r, column=2, value="Expected if all participants complete every card").font = BODY
    ws.cell(row=r, column=3,
            value=f'=COUNTA(Participants!$B$2:$B${N_ROWS+1})*{N_CARDS}').font = BODY

    r = hdr(r + 2, "Mean C1-C5 by verifier status")
    ws.cell(row=r, column=3, value="confirmed").font = BOLD
    ws.cell(row=r, column=4, value="unconfirmed").font = BOLD
    ws.cell(row=r, column=5, value="difference").font = BOLD
    r += 1
    ws.cell(row=r, column=2, value="Mean of the five case items").font = BODY
    ws.cell(row=r, column=3, value=f'=IFERROR(AVERAGEIFS({mc},{st},"confirmed"),"")').font = BOLD
    ws.cell(row=r, column=4, value=f'=IFERROR(AVERAGEIFS({mc},{st},"unconfirmed"),"")').font = BOLD
    ws.cell(row=r, column=5, value=f'=IFERROR(C{r}-D{r},"")').font = BOLD
    for col in "CDE":
        ws[f"{col}{r}"].number_format = "0.00"

    r = hdr(r + 2, 'C6 — "I would act on this on the shop floor"')
    ws.cell(row=r, column=3, value="confirmed").font = BOLD
    ws.cell(row=r, column=4, value="unconfirmed").font = BOLD
    r += 1
    ws.cell(row=r, column=2, value="Answered yes").font = BODY
    ws.cell(row=r, column=3, value=f'=COUNTIFS({st},"confirmed",{c6},"yes")').font = BODY
    ws.cell(row=r, column=4, value=f'=COUNTIFS({st},"unconfirmed",{c6},"yes")').font = BODY
    r += 1
    ws.cell(row=r, column=2, value="Answered at all").font = BODY
    ws.cell(row=r, column=3, value=f'=COUNTIFS({st},"confirmed",{c6},"<>")').font = BODY
    ws.cell(row=r, column=4, value=f'=COUNTIFS({st},"unconfirmed",{c6},"<>")').font = BODY
    r += 1
    ws.cell(row=r, column=2, value="Proportion who would act").font = BOLD
    ws.cell(row=r, column=3, value=f'=IFERROR(C{r-2}/C{r-1},"")').font = BOLD
    ws.cell(row=r, column=4, value=f'=IFERROR(D{r-2}/D{r-1},"")').font = BOLD
    ws[f"C{r}"].number_format = "0.0%"
    ws[f"D{r}"].number_format = "0.0%"
    r += 1
    ws.cell(row=r, column=2,
            value=("The unconfirmed figure is the headline number of the sub-study: the share of "
                   "recommendations an independent model declines to corroborate that experts "
                   "would still act on.")).font = NOTE

    r = hdr(r + 2, "By matched pair — the substantive comparison")
    ws.cell(row=r, column=2, value="pair").font = BOLD
    ws.cell(row=r, column=3, value="confirmed").font = BOLD
    ws.cell(row=r, column=4, value="unconfirmed").font = BOLD
    ws.cell(row=r, column=5, value="difference").font = BOLD
    n_pairs = max(c["pair"] for c in BY_UID.values())
    for k in range(1, n_pairs + 1):
        r += 1
        ws.cell(row=r, column=2, value=k).font = BODY
        ws.cell(row=r, column=3,
                value=f'=IFERROR(AVERAGEIFS({mc},{st},"confirmed",{pr},{k}),"")').font = BODY
        ws.cell(row=r, column=4,
                value=f'=IFERROR(AVERAGEIFS({mc},{st},"unconfirmed",{pr},{k}),"")').font = BODY
        ws.cell(row=r, column=5, value=f'=IFERROR(C{r}-D{r},"")').font = BODY
        for col in "CDE":
            ws[f"{col}{r}"].number_format = "0.00"
    r += 1
    ws.cell(row=r, column=2,
            value=("Spread across these six differences is expected and is not a verifier effect "
                   "— it is how much the individual cards differ. See docs/SIMULATION_REPORT.md.")
            ).font = NOTE

    r = hdr(r + 2, "Explanation and trust")
    ws.cell(row=r, column=2, value="Explanation satisfaction (E1-E8)").font = BODY
    ws.cell(row=r, column=3,
            value=f'=IFERROR(AVERAGE(Participants!$AP$2:$AP${N_ROWS+1}),"")').font = BOLD
    ws[f"C{r}"].number_format = "0.00"
    r += 1
    ws.cell(row=r, column=2, value="Trust composite (T1-T7, distrust items reversed)").font = BODY
    ws.cell(row=r, column=3,
            value=f'=IFERROR(AVERAGE(Participants!$AO$2:$AO${N_ROWS+1}),"")').font = BOLD
    ws[f"C{r}"].number_format = "0.00"
    r += 1
    ws.cell(row=r, column=2, value="Familiarity (T8) — reported separately, never in the composite").font = BODY
    ws.cell(row=r, column=3,
            value=f'=IFERROR(AVERAGE(Participants!$Y$2:$Y${N_ROWS+1}),"")').font = BODY
    ws[f"C{r}"].number_format = "0.00"

    r += 2
    ws.cell(row=r, column=2,
            value=("No significance test appears here, by design. See protocol §6.4: the natural "
                   "participant-level test is confounded, and the valid pair-level alternative is "
                   "underpowered. This study describes.")).font = Font(
        name=FONT, size=9, italic=True, color="B3382C")
    return ws


def main():
    wb = Workbook()
    wb.remove(wb.active)
    build_instructions(wb)
    build_participants(wb)
    ws_cases, case_last = build_cases(wb)
    build_card_key(wb)
    build_summary(wb, case_last)
    wb.save(OUTFILE)
    print("wrote", OUTFILE)
    print(f"  Participants: {N_ROWS} rows ready")
    print(f"  Cases: {N_ROWS} x {N_CARDS} = {N_ROWS*N_CARDS} rows ready")


if __name__ == "__main__":
    main()
