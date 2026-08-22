#!/usr/bin/env python3
"""
12_analyze_asrun.py — Analysis for the expert evaluation AS ACTUALLY RUN.

Twelve case cards per participant, chosen by the researcher rather than sampled
as verifier-matched pairs. This script therefore makes no assumption about
verifier status. It reports:

  * participants, roles, experience, session length
  * per-item and per-card distributions of C1-C5
  * C6 — the proportion of recommendations experts would act on   [the headline]
  * explanation satisfaction (Hoffman ESS, E1-E8)
  * trust (Jian et al., T1-T3 reverse-scored, T8 excluded from the composite)
  * adoption (A1-A5, reported item by item — not a validated composite)
  * agreement between raters, and internal consistency
  * free-text responses, exported for coding

If the workbook's 'Card set' sheet carries a verifier_status for each card, the
script adds the confirmed/unconfirmed comparison and labels it POST HOC — the
cards were not selected on that basis, so it is an observation about a set that
happened to contain both, not a designed contrast. If every card shares one
status, it reports that fact instead, which is a stronger and simpler statement.

Usage:  python3 12_analyze_asrun.py <workbook.xlsx> <label>
Output: analysis/asrun_results_<label>.json
        analysis/asrun_table_items_<label>.csv
        analysis/asrun_table_bycard_<label>.csv
        analysis/asrun_freetext_<label>.csv
        figures/asrun_c6_<label>.png
        figures/asrun_items_<label>.png
        figures/asrun_scales_<label>.png
"""

import json
import os
import sys
import numpy as np
import pandas as pd
from scipy import stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASE_ITEMS = ["c1", "c2", "c3", "c4", "c5"]
ITEM_LABEL = {"c1": "C1  Technically sound", "c2": "C2  Implementable",
              "c3": "C3  Change size appropriate", "c4": "C4  Right parameters chosen",
              "c5": "C5  Would fix the defect"}
E_ITEMS = [f"e{i}" for i in range(1, 9)]
T_ITEMS = [f"t{i}" for i in range(1, 9)]
T_REVERSE = ["t1", "t2", "t3"]
T_COMPOSITE = ["t1", "t2", "t3", "t4", "t5", "t6", "t7"]
A_ITEMS = [f"a{i}" for i in range(1, 6)]
PALETTE = ["#B03A2E", "#D98880", "#BDC3C7", "#7FB3D5", "#1F618D"]


def num(s):
    """Coerce a Series or DataFrame to numeric, non-numeric becoming NaN."""
    if isinstance(s, pd.DataFrame):
        return s.apply(pd.to_numeric, errors="coerce")
    return pd.to_numeric(s, errors="coerce")


def load(path):
    parts = pd.read_excel(path, sheet_name="Participants", dtype=object)
    cases = pd.read_excel(path, sheet_name="Cases", dtype=object)
    try:
        cards = pd.read_excel(path, sheet_name="Card set", dtype=object)
    except Exception:
        cards = pd.DataFrame()
    for d in (parts, cases, cards):
        if not d.empty:
            d.columns = [str(c).strip() for c in d.columns]

    parts = parts[parts["participant_code"].notna()].copy()
    parts = parts[parts["participant_code"].astype(str).str.match(r"^P\d+$", na=False)]
    parts = parts[num(parts[E_ITEMS + T_ITEMS + A_ITEMS]).notna().any(axis=1)
                  | parts["role"].notna()]

    cases = cases[cases["participant_code"].astype(str).str.match(r"^P\d+$", na=False)]
    cases = cases[num(cases[CASE_ITEMS]).notna().any(axis=1)
                  | cases["c6_would_act"].notna()].copy()
    cases["card_position"] = num(cases["card_position"])
    for it in CASE_ITEMS:
        cases[it] = num(cases[it])
    cases["mean_c"] = cases[CASE_ITEMS].mean(axis=1, skipna=True)
    cases["c6"] = (cases["c6_would_act"].astype(str).str.strip().str.lower()
                   .map({"yes": 1, "no": 0}))

    status = {}
    if not cards.empty and "verifier_status" in cards.columns:
        for _, rr in cards.iterrows():
            p = num(pd.Series([rr.get("card_position")])).iloc[0]
            s = str(rr.get("verifier_status", "")).strip().lower()
            if pd.notna(p) and s in ("confirmed", "unconfirmed"):
                status[int(p)] = s
    cases["verifier_status"] = cases["card_position"].map(status).fillna("unknown")

    labels = {}
    if not cards.empty and "card_label" in cards.columns:
        for _, rr in cards.iterrows():
            p = num(pd.Series([rr.get("card_position")])).iloc[0]
            if pd.notna(p) and pd.notna(rr.get("card_label")):
                labels[int(p)] = str(rr["card_label"]).strip()
    cases["card_label"] = cases["card_position"].map(labels)
    return parts, cases, cards


def cronbach(X):
    X = np.asarray(X, dtype=float)
    X = X[~np.isnan(X).any(axis=1)]
    k = X.shape[1]
    if X.shape[0] < 3 or k < 2:
        return None
    return float(k / (k - 1) * (1 - X.var(axis=0, ddof=1).sum() / X.sum(axis=1).var(ddof=1)))


def icc2k(mat):
    X = np.asarray(mat, dtype=float)
    X = X[:, ~np.isnan(X).all(axis=0)]
    X = X[~np.isnan(X).any(axis=1)]
    n, k = X.shape
    if n < 2 or k < 2:
        return None
    g = X.mean()
    msr = k * ((X.mean(1) - g) ** 2).sum() / (n - 1)
    msc = n * ((X.mean(0) - g) ** 2).sum() / (k - 1)
    mse = ((X - X.mean(1, keepdims=True) - X.mean(0, keepdims=True) + g) ** 2).sum() \
        / ((n - 1) * (k - 1))
    den = msr + (msc - mse) / n
    return float((msr - mse) / den) if den else None


def analyse(path, label):
    parts, cases, cards = load(path)
    os.makedirs(os.path.join(ROOT, "analysis"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)

    for it in E_ITEMS + T_ITEMS + A_ITEMS:
        parts[it] = num(parts[it])
    for t in T_REVERSE:
        parts[t + "_rev"] = 6 - parts[t]
    parts["trust_composite"] = parts[[t + "_rev" if t in T_REVERSE else t
                                      for t in T_COMPOSITE]].mean(axis=1)
    parts["expl_sat"] = parts[E_ITEMS].mean(axis=1)

    res = {
        "SOURCE": os.path.basename(path),
        "design": ("Twelve case cards per participant, selected by the researcher. "
                   "NOT a verifier-matched pair design. Comparisons by verifier "
                   "status, where reported below, are POST HOC."),
        "n_participants": int(len(parts)),
        "n_case_responses": int(cases["mean_c"].notna().sum()),
        "cards_per_participant": int(cases["card_position"].max())
        if cases["card_position"].notna().any() else None,
        "roles": parts["role"].astype(str).value_counts().to_dict(),
        "experience": parts["experience_band"].astype(str).value_counts().to_dict(),
        "spc_familiarity": parts["spc_familiarity"].astype(str).value_counts().to_dict(),
        "prior_ai_use": parts["prior_ai_use"].astype(str).value_counts().to_dict(),
        "language_read": parts["language_read"].astype(str).value_counts().to_dict(),
        "mean_duration_min": (float(num(parts["duration_min"]).mean())
                              if "duration_min" in parts else None),
    }

    # ── per-item distributions ──────────────────────────────────────────────
    rows = []
    for it in CASE_ITEMS:
        v = cases[it].dropna()
        counts = v.value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        rows.append(dict(item=ITEM_LABEL[it], n=int(v.size),
                         median=float(v.median()), mean=round(float(v.mean()), 3),
                         sd=round(float(v.std(ddof=1)), 3),
                         **{f"n_{i}": int(counts[i]) for i in range(1, 6)},
                         pct_agree=round(float((v >= 4).mean() * 100), 1)))
    pd.DataFrame(rows).to_csv(
        os.path.join(ROOT, "analysis", f"asrun_table_items_{label}.csv"), index=False)
    res["per_item"] = rows

    # ── per-card ────────────────────────────────────────────────────────────
    bycard = []
    for pos, g in cases.groupby("card_position"):
        if pd.isna(pos):
            continue
        c6 = g["c6"].dropna()
        bycard.append(dict(
            card_position=int(pos),
            card_label=(g["card_label"].dropna().iloc[0]
                        if g["card_label"].notna().any() else ""),
            verifier_status=g["verifier_status"].iloc[0],
            n=int(g["mean_c"].notna().sum()),
            mean_c1_c5=round(float(g["mean_c"].mean()), 3),
            **{it: round(float(g[it].mean()), 3) for it in CASE_ITEMS},
            would_act_yes=int(c6.sum()), would_act_n=int(c6.size),
            would_act_pct=round(float(c6.mean() * 100), 1) if c6.size else None))
    bycard.sort(key=lambda d: d["card_position"])
    pd.DataFrame(bycard).to_csv(
        os.path.join(ROOT, "analysis", f"asrun_table_bycard_{label}.csv"), index=False)
    res["per_card"] = bycard

    # ── C6, the headline ────────────────────────────────────────────────────
    c6 = cases["c6"].dropna()
    per_p = cases.groupby("participant_code")["c6"].mean().dropna()
    res["c6_would_act"] = {
        "n_yes": int(c6.sum()), "n_total": int(c6.size),
        "proportion": round(float(c6.mean()), 4) if c6.size else None,
        "per_participant_proportion": {k: round(float(v), 3) for k, v in per_p.items()},
        "participant_level_mean": round(float(per_p.mean()), 4) if per_p.size else None,
        "participant_level_range": [round(float(per_p.min()), 3),
                                    round(float(per_p.max()), 3)] if per_p.size else None,
        "note": ("Pooled proportion counts every card response equally. The "
                 "participant-level mean weights each expert equally; report both."),
    }

    # ── scales ──────────────────────────────────────────────────────────────
    def block(items, frame):
        out = {}
        for it in items:
            v = frame[it].dropna()
            if v.empty:
                continue
            out[it] = dict(n=int(v.size), median=float(v.median()),
                           mean=round(float(v.mean()), 2),
                           dist=[int((v == k).sum()) for k in range(1, 6)])
        return out

    res["explanation_E"] = block(E_ITEMS, parts)
    res["trust_T_raw"] = block(T_ITEMS, parts)
    res["adoption_A"] = block(A_ITEMS, parts)
    res["explanation_satisfaction_mean"] = (round(float(parts["expl_sat"].mean()), 3)
                                            if parts["expl_sat"].notna().any() else None)
    res["trust_composite_mean"] = (round(float(parts["trust_composite"].mean()), 3)
                                   if parts["trust_composite"].notna().any() else None)
    res["scoring_notes"] = {
        "T1_T3": "Distrust items (Jian, Bisantz & Drury) — reverse-scored before the composite.",
        "T8": "Familiarity item — reported separately, excluded from the trust composite.",
        "E1_E8": "Hoffman et al. Explanation Satisfaction Scale.",
        "A1_A5": "Adapted for this study; not a validated instrument — report item by item.",
    }

    # ── reliability ─────────────────────────────────────────────────────────
    mat = cases.pivot_table(index="card_position", columns="participant_code",
                            values="mean_c")
    res["inter_rater_icc2k"] = (round(icc2k(mat.values), 3)
                                if icc2k(mat.values) is not None else None)
    n = len(parts)
    res["cronbach_alpha"] = {
        "explanation_E1_E8": (round(cronbach(parts[E_ITEMS]), 3)
                              if n >= 10 and cronbach(parts[E_ITEMS]) else "n<10, not reported"),
        "trust_T1_T7_reversed": (
            round(cronbach(parts[[t + "_rev" if t in T_REVERSE else t
                                  for t in T_COMPOSITE]]), 3)
            if n >= 10 else "n<10, not reported"),
        "note": "Indicative only at this sample size.",
    }

    # ── post-hoc verifier comparison, only if the card set supplies it ──────
    known = cases[cases["verifier_status"].isin(["confirmed", "unconfirmed"])]
    statuses = set(known["verifier_status"])
    if not statuses:
        res["verifier_comparison"] = {
            "available": False,
            "reason": ("No verifier status recorded on the 'Card set' sheet. The cards "
                       "were not selected on that basis, so no comparison is reported. "
                       "State this plainly in §4.8 rather than implying the contrast "
                       "was tested."),
        }
    elif len(statuses) == 1:
        only = statuses.pop()
        res["verifier_comparison"] = {
            "available": False,
            "all_cards_same_status": only,
            "n_cards": int(known["card_position"].nunique()),
            "reason": (f"Every card carried a {only} recommendation, so no within-study "
                       f"contrast exists."),
            "how_to_report": (
                f"State it directly: all {int(known['card_position'].nunique())} "
                f"recommendations shown were {only} by the independent verifier, and "
                f"experts said they would act on "
                f"{round(float(c6.mean()) * 100, 1)}% of them. That is a cleaner "
                f"over-reliance statement than a comparison would have been."),
        }
    else:
        a = known[known["verifier_status"] == "confirmed"]["mean_c"].dropna()
        b = known[known["verifier_status"] == "unconfirmed"]["mean_c"].dropna()
        pc = known.pivot_table(index="participant_code", columns="verifier_status",
                               values="mean_c")
        d = (pc.get("confirmed") - pc.get("unconfirmed")).dropna() \
            if {"confirmed", "unconfirmed"} <= set(pc.columns) else pd.Series(dtype=float)
        ca = known[known["verifier_status"] == "confirmed"]["c6"].dropna()
        cb = known[known["verifier_status"] == "unconfirmed"]["c6"].dropna()
        res["verifier_comparison"] = {
            "available": True,
            "POST_HOC": ("Cards were not selected or matched on verifier status. This is "
                         "an observation about an unbalanced, unmatched set — not a "
                         "designed contrast, and not to be described as one."),
            "n_cards_confirmed": int(known[known["verifier_status"] == "confirmed"]
                                     ["card_position"].nunique()),
            "n_cards_unconfirmed": int(known[known["verifier_status"] == "unconfirmed"]
                                       ["card_position"].nunique()),
            "mean_c_confirmed": round(float(a.mean()), 3) if a.size else None,
            "mean_c_unconfirmed": round(float(b.mean()), 3) if b.size else None,
            "would_act_confirmed": (f"{int(ca.sum())}/{int(ca.size)} "
                                    f"({round(float(ca.mean())*100,1)}%)") if ca.size else None,
            "would_act_unconfirmed": (f"{int(cb.sum())}/{int(cb.size)} "
                                      f"({round(float(cb.mean())*100,1)}%)") if cb.size else None,
            "per_participant_difference": {k: round(float(v), 3) for k, v in d.items()},
            "no_test": ("No significance test is reported. The cards are unmatched and "
                        "few, and every participant saw the same set, which confounds "
                        "card identity with verifier status (see analysis/design_check.json)."),
        }

    # ── free text ───────────────────────────────────────────────────────────
    ft = []
    for _, rr in cases.iterrows():
        t = str(rr.get("c7_what_instead", "") or "").strip()
        if t and t.lower() != "nan":
            ft.append(dict(participant=rr["participant_code"],
                           card_position=int(rr["card_position"]),
                           field="C7", text=t))
    for _, rr in parts.iterrows():
        for q in ("q1", "q2", "q3"):
            t = str(rr.get(q, "") or "").strip()
            if t and t.lower() != "nan":
                ft.append(dict(participant=rr["participant_code"], card_position="",
                               field=q.upper(), text=t))
    pd.DataFrame(ft).to_csv(
        os.path.join(ROOT, "analysis", f"asrun_freetext_{label}.csv"), index=False)
    res["free_text_responses"] = len(ft)

    figures(cases, parts, bycard, label)
    return res


def figures(cases, parts, bycard, label):
    fd = os.path.join(ROOT, "figures")

    # C6 by card
    fig, ax = plt.subplots(figsize=(8.4, 4.3))
    pos = [d["card_position"] for d in bycard]
    pct = [d["would_act_pct"] or 0 for d in bycard]
    overall = cases["c6"].dropna().mean() * 100 if cases["c6"].notna().any() else 0
    ax.bar(pos, pct, color="#1F618D", width=.62)
    ax.axhline(overall, ls="--", lw=1.2, color="#B03A2E")
    ax.text(pos[-1] if pos else 0, overall + 2, f"overall {overall:.1f}%",
            ha="right", fontsize=9, color="#B03A2E")
    ax.set_xticks(pos)
    ax.set_ylim(0, 100)
    ax.set_xlabel("Case card")
    ax.set_ylabel('C6 — would act on the shop floor (%)')
    ax.set_title("Behavioural intention by case", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, f"asrun_c6_{label}.png"), dpi=200)
    plt.close(fig)

    # C1-C5 diverging
    fig, ax = plt.subplots(figsize=(8.6, 3.6))
    for y, it in enumerate(CASE_ITEMS):
        v = cases[it].dropna()
        if v.empty:
            continue
        counts = [int((v == k).sum()) for k in range(1, 6)]
        tot = sum(counts) or 1
        p = [c / tot * 100 for c in counts]
        left = -(p[0] + p[1] + p[2] / 2)
        for i, w in enumerate(p):
            ax.barh(y, w, left=left, color=PALETTE[i], edgecolor="white", height=.7)
            left += w
    ax.axvline(0, color="#333", lw=1)
    ax.set_yticks(range(len(CASE_ITEMS)))
    ax.set_yticklabels([ITEM_LABEL[i] for i in CASE_ITEMS], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel("% of case responses")
    ax.set_title("Case ratings, all cards pooled", fontsize=11)
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, f"asrun_items_{label}.png"), dpi=200)
    plt.close(fig)

    # scales
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.4))
    blocks = [("Explanation (E1–E8)", E_ITEMS),
              ("Trust (T1–T7, reversed)",
               [t + "_rev" if t in T_REVERSE else t for t in T_COMPOSITE]),
              ("Adoption (A1–A5)", A_ITEMS)]
    for ax, (title, items) in zip(axes, blocks):
        for y, it in enumerate(items):
            v = parts[it].dropna()
            if v.empty:
                continue
            counts = [int((v == k).sum()) for k in range(1, 6)]
            tot = sum(counts) or 1
            p = [c / tot * 100 for c in counts]
            left = -(p[0] + p[1] + p[2] / 2)
            for i, w in enumerate(p):
                ax.barh(y, w, left=left, color=PALETTE[i], edgecolor="white", height=.72)
                left += w
        ax.axvline(0, color="#333", lw=1)
        ax.set_yticks(range(len(items)))
        ax.set_yticklabels([i.upper().replace("_REV", " (r)") for i in items], fontsize=8)
        ax.invert_yaxis()
        ax.set_xlabel("% of participants")
        ax.set_title(title, fontsize=10)
        ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, f"asrun_scales_{label}.png"), dpi=200)
    plt.close(fig)


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: 12_analyze_asrun.py <workbook.xlsx> [label]")
    path = sys.argv[1]
    label = sys.argv[2] if len(sys.argv) > 2 else "real"
    res = analyse(path, label)
    out = os.path.join(ROOT, "analysis", f"asrun_results_{label}.json")
    json.dump(res, open(out, "w"), indent=2, ensure_ascii=False)

    print(f"\n══ {label} — study as run ══")
    print(f"participants        {res['n_participants']}")
    print(f"case responses      {res['n_case_responses']}")
    print(f"roles               {res['roles']}")
    c = res["c6_would_act"]
    if c["proportion"] is not None:
        print(f"\nC6 would act        {c['proportion']:.1%} "
              f"({c['n_yes']}/{c['n_total']} card responses)")
        print(f"  per participant   mean {c['participant_level_mean']:.1%}, "
              f"range {c['participant_level_range']}")
    print(f"\nExplanation satisfaction  {res['explanation_satisfaction_mean']}")
    print(f"Trust composite           {res['trust_composite_mean']}")
    print(f"ICC(2,k) across raters    {res['inter_rater_icc2k']}")
    v = res["verifier_comparison"]
    print(f"\nVerifier comparison: {'available' if v.get('available') else 'not available'}")
    print("  " + (v.get("reason") or v.get("POST_HOC", "")))
    print(f"\nFree-text responses captured: {res['free_text_responses']}")
    print("->", out)


if __name__ == "__main__":
    main()
