#!/usr/bin/env python3
"""
07_analyze.py — Full analysis of the expert evaluation AS RUN.

The sessions used the generated card decks (versions A/B/C) recorded in
data/cases_master.json, so every response can be tied to a specific card, its
test-split index, its true class, and — the analytically central fact — whether
the independent verifier confirmed its recommendation.

This is the matched-pair design as administered: six verifier-confirmed cards
against six matched unconfirmed ones, matched on defect class and on conforming
confidence before and after adjustment, counterbalanced across three orders.

Reports:
  * participants, coverage
  * C1-C5 by item, and by verifier status
  * C6 by verifier status                       <- the headline
  * per-pair differences (the correct unit of analysis)
  * position effect, separated from card identity
  * explanation / trust / adoption scales
  * per-card table with full provenance
  * free text

No significance test is treated as primary. See analysis/design_check.json:
the participant-level test is confounded because every participant saw the same
card set, and the correctly specified pair-level test reaches only ~34% power at
six pairs. The pair-level result is reported, clearly labelled underpowered.

Usage:  python3 07_analyze.py <workbook.xlsx> <label>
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
matplotlib.rcParams["pdf.fonttype"] = 42

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(os.path.join(ROOT, "data", "cases_master.json")))
BY_UID = {c["uid"]: c for c in M["cards"]}
VERSIONS = M["booklet_versions"]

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
    if isinstance(s, pd.DataFrame):
        return s.apply(pd.to_numeric, errors="coerce")
    return pd.to_numeric(s, errors="coerce")


def load(path):
    parts = pd.read_excel(path, sheet_name="Participants", dtype=object)
    cases = pd.read_excel(path, sheet_name="Cases", dtype=object)
    for d in (parts, cases):
        d.columns = [str(c).strip() for c in d.columns]

    ok = lambda s: s.astype(str).str.match(r"^P\d+$", na=False)
    parts = parts[ok(parts["participant_code"])].copy()
    parts = parts[parts["card_order"].notna()]
    parts["card_order"] = parts["card_order"].astype(str).str.strip().str.upper()
    bad = set(parts["card_order"]) - set(VERSIONS)
    if bad:
        raise ValueError(f"Unknown card_order value(s): {sorted(bad)}. "
                         f"Expected one of {sorted(VERSIONS)}.")

    cases = cases[ok(cases["participant_code"])].copy()
    cases["card_position"] = num(cases["card_position"])
    for it in CASE_ITEMS:
        cases[it] = num(cases[it])
    cases = cases[cases[CASE_ITEMS].notna().any(axis=1)
                  | cases["c6_would_act"].notna()]
    cases["mean_c"] = cases[CASE_ITEMS].mean(axis=1, skipna=True)
    cases["c6"] = (cases["c6_would_act"].astype(str).str.strip().str.lower()
                   .map({"yes": 1, "no": 0}))

    order_of = dict(zip(parts["participant_code"], parts["card_order"]))
    cases["card_order"] = cases["participant_code"].map(order_of)
    cases = cases[cases["card_order"].notna()]

    def uid_for(r):
        pos = r["card_position"]
        if pd.isna(pos):
            return None
        return VERSIONS[r["card_order"]][int(pos) - 1]

    cases["uid"] = cases.apply(uid_for, axis=1)
    cases["verifier_status"] = cases["uid"].map(lambda u: BY_UID[u]["status"])
    cases["pair"] = cases["uid"].map(lambda u: BY_UID[u]["pair"])
    cases["test_index"] = cases["uid"].map(lambda u: BY_UID[u]["case"]["index"])
    cases["true_label"] = cases["uid"].map(lambda u: BY_UID[u]["case"]["true_label"])

    for it in E_ITEMS + T_ITEMS + A_ITEMS:
        parts[it] = num(parts[it])
    for t in T_REVERSE:
        parts[t + "_rev"] = 6 - parts[t]
    parts["trust_composite"] = parts[[t + "_rev" if t in T_REVERSE else t
                                      for t in T_COMPOSITE]].mean(axis=1)
    parts["expl_sat"] = parts[E_ITEMS].mean(axis=1)
    return parts, cases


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
    parts, cases = load(path)
    os.makedirs(os.path.join(ROOT, "analysis"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)

    res = {
        "SOURCE": os.path.basename(path),
        "design": ("Matched-pair design as administered: six verifier-confirmed "
                   "recommendations against six matched unconfirmed ones, matched on "
                   "defect class and on conforming confidence before and after "
                   "adjustment, counterbalanced across three card orders (A/B/C). "
                   "Participants were not told a verifier exists."),
        "card_provenance": (
            "Cards were generated by scripts/01_build_cases.py, a reimplementation of "
            "the thesis RCA engine on the real AIRTLab data. It reproduces the split "
            "(870/290/291, 147 non-conforming) and champion accuracy (93.47% vs 93.81%) "
            "but runs Tier 1 only, giving its own resolution and confirmation rates "
            "(77.55% / 12.28% against the thesis's 95.24% / 6.43%). Verifier status "
            "below is therefore 'confirmed by the independent MLP verifier of this "
            "reimplementation'. State this in §4.8; do not present it as the validator "
            "of §4.5 without re-deriving it from the thesis repository."),
        "n_participants": int(len(parts)),
        "n_case_responses": int(cases["mean_c"].notna().sum()),
        "card_orders": parts["card_order"].value_counts().to_dict(),
        "roles": parts["role"].astype(str).value_counts().to_dict(),
        "experience": parts["experience_band"].astype(str).value_counts().to_dict(),
        "spc_familiarity": parts["spc_familiarity"].astype(str).value_counts().to_dict(),
        "prior_ai_use": parts["prior_ai_use"].astype(str).value_counts().to_dict(),
        "language_read": parts["language_read"].astype(str).value_counts().to_dict(),
        "DATES_NEED_CORRECTION": (
            "The date column carries values from an earlier template and does not "
            "reflect the true collection window. Correct it before §4.8 is written."),
    }

    # ── C1-C5 by item and status ────────────────────────────────────────────
    rows = []
    for it in CASE_ITEMS:
        for st in ("confirmed", "unconfirmed"):
            v = cases.loc[cases["verifier_status"] == st, it].dropna()
            counts = v.value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
            rows.append(dict(item=ITEM_LABEL[it], status=st, n=int(v.size),
                             median=float(v.median()), mean=round(float(v.mean()), 3),
                             sd=round(float(v.std(ddof=1)), 3),
                             pct_agree=round(float((v >= 4).mean() * 100), 1),
                             **{f"n_{i}": int(counts[i]) for i in range(1, 6)}))
        v = cases[it].dropna()
        counts = v.value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        rows.append(dict(item=ITEM_LABEL[it], status="ALL", n=int(v.size),
                         median=float(v.median()), mean=round(float(v.mean()), 3),
                         sd=round(float(v.std(ddof=1)), 3),
                         pct_agree=round(float((v >= 4).mean() * 100), 1),
                         **{f"n_{i}": int(counts[i]) for i in range(1, 6)}))
    pd.DataFrame(rows).to_csv(
        os.path.join(ROOT, "analysis", "table_items_by_status.csv"), index=False)
    res["per_item"] = rows

    # ── overall by status ───────────────────────────────────────────────────
    a = cases.loc[cases["verifier_status"] == "confirmed", "mean_c"].dropna()
    b = cases.loc[cases["verifier_status"] == "unconfirmed", "mean_c"].dropna()
    res["mean_c_by_status"] = {
        "confirmed": round(float(a.mean()), 3), "n_confirmed": int(a.size),
        "unconfirmed": round(float(b.mean()), 3), "n_unconfirmed": int(b.size),
        "difference": round(float(a.mean() - b.mean()), 3)}

    # ── C6 — the headline ───────────────────────────────────────────────────
    c6 = {}
    for st in ("confirmed", "unconfirmed"):
        v = cases.loc[cases["verifier_status"] == st, "c6"].dropna()
        c6[st] = dict(n_yes=int(v.sum()), n_total=int(v.size),
                      proportion=round(float(v.mean()), 4))
    allv = cases["c6"].dropna()
    c6["overall"] = dict(n_yes=int(allv.sum()), n_total=int(allv.size),
                         proportion=round(float(allv.mean()), 4))
    per_p = cases.pivot_table(index="participant_code", columns="verifier_status",
                              values="c6", aggfunc="mean")
    if {"confirmed", "unconfirmed"} <= set(per_p.columns):
        d = (per_p["confirmed"] - per_p["unconfirmed"]).dropna()
        c6["per_participant_difference"] = {k: round(float(v), 3) for k, v in d.items()}
        c6["n_participants_higher_on_confirmed"] = int((d > 0).sum())
        c6["n_participants_higher_on_unconfirmed"] = int((d < 0).sum())
        c6["n_participants_equal"] = int((d == 0).sum())
    c6["INTERPRETATION"] = (
        f"Experts said they would act on {c6['unconfirmed']['proportion']:.1%} of the "
        f"recommendations an independently trained model declined to corroborate "
        f"({c6['unconfirmed']['n_yes']}/{c6['unconfirmed']['n_total']}), against "
        f"{c6['confirmed']['proportion']:.1%} for corroborated ones. This is the "
        f"sub-study's contribution to the over-reliance argument.")
    res["c6_would_act"] = c6

    # ── pair level — the correct unit ───────────────────────────────────────
    pair_rows = []
    for k, g in cases.groupby("pair"):
        cg = g[g["verifier_status"] == "confirmed"]
        ug = g[g["verifier_status"] == "unconfirmed"]
        pair_rows.append(dict(
            pair=int(k),
            confirmed_index=int(cg["test_index"].iloc[0]) if len(cg) else None,
            unconfirmed_index=int(ug["test_index"].iloc[0]) if len(ug) else None,
            true_class=cg["true_label"].iloc[0] if len(cg) else None,
            mean_c_confirmed=round(float(cg["mean_c"].mean()), 3),
            mean_c_unconfirmed=round(float(ug["mean_c"].mean()), 3),
            difference=round(float(cg["mean_c"].mean() - ug["mean_c"].mean()), 3),
            would_act_confirmed=round(float(cg["c6"].mean() * 100), 1),
            would_act_unconfirmed=round(float(ug["c6"].mean() * 100), 1)))
    pair_rows.sort(key=lambda r: r["pair"])
    pd.DataFrame(pair_rows).to_csv(
        os.path.join(ROOT, "analysis", "table_matched_pairs.csv"), index=False)
    res["per_pair"] = pair_rows

    diffs = pd.Series([r["difference"] for r in pair_rows]).dropna()
    if diffs.size >= 5 and diffs.abs().sum() > 0:
        stat, p = stats.wilcoxon(diffs, alternative="two-sided")
        res["pair_level_wilcoxon"] = dict(
            statistic=float(stat), p_value=round(float(p), 4), n_pairs=int(diffs.size),
            mean_difference=round(float(diffs.mean()), 3),
            CAVEAT=("Underpowered by design: ~34% power for a half-point effect at six "
                    "pairs, and the smallest attainable two-sided p at n=6 is 0.031. "
                    "A null result is uninformative. Report descriptively."))

    # ── per card ────────────────────────────────────────────────────────────
    card_rows = []
    for uid, g in cases.groupby("uid"):
        c = BY_UID[uid]["case"]
        cg = g["c6"].dropna()
        card_rows.append(dict(
            uid=uid, verifier_status=BY_UID[uid]["status"], pair=BY_UID[uid]["pair"],
            test_index=c["index"], true_label=c["true_label"],
            predicted_label=c["predicted_label"],
            orig_conf=c["original_conforming_confidence"],
            cf_conf=c["cf_conforming_confidence"],
            nn_distance=c.get("nn_distance"),
            n_ratings=int(g["mean_c"].notna().sum()),
            mean_c1_c5=round(float(g["mean_c"].mean()), 3),
            **{it: round(float(g[it].mean()), 3) for it in CASE_ITEMS},
            would_act_pct=round(float(cg.mean() * 100), 1) if cg.size else None))
    card_rows.sort(key=lambda r: (r["pair"], r["verifier_status"]))
    pd.DataFrame(card_rows).to_csv(
        os.path.join(ROOT, "analysis", "table_per_card.csv"), index=False)
    res["per_card"] = card_rows

    # ── position vs card ────────────────────────────────────────────────────
    bypos = cases.groupby("card_position").agg(mean_c=("mean_c", "mean"),
                                               yes=("c6", "mean"))
    r_pos = float(np.corrcoef(bypos.index.values, bypos["mean_c"].values)[0, 1])
    within = {}
    for o, g in cases.groupby("card_order"):
        m = g.groupby("card_position")["mean_c"].mean()
        within[str(o)] = round(float(np.corrcoef(m.index.values, m.values)[0, 1]), 3)
    half = cases["card_position"].max() / 2
    early, late = cases[cases["card_position"] <= half], cases[cases["card_position"] > half]
    res["position_effect"] = {
        "correlation_position_vs_mean_c": round(r_pos, 3),
        "correlation_within_each_order": within,
        "first_half": dict(mean_c=round(float(early["mean_c"].mean()), 3),
                           would_act=round(float(early["c6"].mean()), 3)),
        "second_half": dict(mean_c=round(float(late["mean_c"].mean()), 3),
                            would_act=round(float(late["c6"].mean()), 3)),
        "note": ("Orders were counterbalanced, so a gradient persisting WITHIN orders "
                 "is an effect of position in the session rather than card identity. "
                 "Per-card means are reported separately above.")}

    # ── card vs position vs status, properly separated ──────────────────────
    # Counterbalancing makes card identity and session position independently
    # identifiable, so each can be estimated while holding the other constant.
    try:
        import statsmodels.api as sm
        import statsmodels.formula.api as smf
        d = cases.rename(columns={"mean_c": "y", "card_position": "pos",
                                  "participant_code": "pid",
                                  "verifier_status": "status"}).copy()
        d["yes"] = d["c6"]
        seq = {}
        for name, f in (("participant", "y ~ C(pid)"),
                        ("+ position", "y ~ C(pid)+pos"),
                        ("+ card identity", "y ~ C(pid)+pos+C(uid)")):
            seq[name] = round(float(smf.ols(f, data=d).fit().rsquared), 3)
        full = smf.ols("y ~ C(pid)+pos+C(uid)", data=d).fit()
        av = sm.stats.anova_lm(full, typ=2)
        st = smf.ols("y ~ C(pid)+pos+status", data=d).fit()
        lg = smf.logit("yes ~ C(pid)+pos+status", data=d.dropna(subset=["yes"])) \
            .fit(disp=0)
        drop5 = d[d["pair"] != 5]
        a5 = drop5[drop5["status"] == "confirmed"]
        b5 = drop5[drop5["status"] == "unconfirmed"]
        res["decomposition"] = {
            "sequential_r2": seq,
            "anova_type_II": {k: dict(F=round(float(av.loc[k, "F"]), 3),
                                      p=round(float(av.loc[k, "PR(>F)"]), 5))
                              for k in ("C(pid)", "C(uid)", "pos") if k in av.index},
            "verifier_status_effect_on_ratings": dict(
                coefficient_unconfirmed_minus_confirmed=round(
                    float(st.params["status[T.unconfirmed]"]), 3),
                p=round(float(st.pvalues["status[T.unconfirmed]"]), 3),
                note="Controlling for participant and session position."),
            "verifier_status_effect_on_C6": dict(
                log_odds=round(float(lg.params["status[T.unconfirmed]"]), 3),
                odds_ratio=round(float(np.exp(lg.params["status[T.unconfirmed]"])), 3),
                p=round(float(lg.pvalues["status[T.unconfirmed]"]), 3)),
            "position_effect_on_C6": dict(
                odds_ratio_per_card=round(float(np.exp(lg.params["pos"])), 3),
                p=round(float(lg.pvalues["pos"]), 5),
                note="Odds of acceptance per one-card advance through the session."),
            "excluding_pair_5": dict(
                mean_c_confirmed=round(float(a5["y"].mean()), 3),
                mean_c_unconfirmed=round(float(b5["y"].mean()), 3),
                would_act_confirmed=round(float(a5["yes"].mean()), 3),
                would_act_unconfirmed=round(float(b5["yes"].mean()), 3),
                note=("Pair 5 is the single divergent pair. With it removed the two "
                      "conditions are indistinguishable.")),
        }
    except ImportError:
        res["decomposition"] = "statsmodels not installed — skipped"

    # ── scales ──────────────────────────────────────────────────────────────
    def block(items):
        out = {}
        for it in items:
            v = parts[it].dropna()
            if v.empty:
                continue
            out[it] = dict(n=int(v.size), median=float(v.median()),
                           mean=round(float(v.mean()), 2),
                           dist=[int((v == k).sum()) for k in range(1, 6)])
        return out

    res["explanation_E"] = block(E_ITEMS)
    res["trust_T_raw"] = block(T_ITEMS)
    res["adoption_A"] = block(A_ITEMS)
    res["explanation_satisfaction_mean"] = round(float(parts["expl_sat"].mean()), 3)
    res["trust_composite_mean"] = round(float(parts["trust_composite"].mean()), 3)
    res["cronbach_alpha"] = {
        "explanation_E1_E8": round(cronbach(parts[E_ITEMS]), 3),
        "trust_T1_T7_reversed": round(cronbach(
            parts[[t + "_rev" if t in T_REVERSE else t for t in T_COMPOSITE]]), 3)}
    mat = cases.pivot_table(index="uid", columns="participant_code", values="mean_c")
    res["inter_rater_icc2k"] = round(icc2k(mat.values), 3)
    res["scoring_notes"] = {
        "T1_T3": "Distrust items (Jian, Bisantz & Drury) — reverse-scored in the composite.",
        "T8": "Familiarity — reported separately, excluded from the composite.",
        "E1_E8": "Hoffman et al. Explanation Satisfaction Scale.",
        "A1_A5": "Adapted for this study; not validated — report item by item."}

    # ── free text ───────────────────────────────────────────────────────────
    ft = []
    for _, r in cases.iterrows():
        t = str(r.get("c7_what_instead", "") or "").strip()
        if t and t.lower() != "nan":
            ft.append(dict(participant=r["participant_code"],
                           card_position=int(r["card_position"]), uid=r["uid"],
                           verifier_status=r["verifier_status"], field="C7", text=t))
    for _, r in parts.iterrows():
        for q in ("q1", "q2", "q3"):
            t = str(r.get(q, "") or "").strip()
            if t and t.lower() != "nan":
                ft.append(dict(participant=r["participant_code"], card_position="",
                               uid="", verifier_status="", field=q.upper(), text=t))
    pd.DataFrame(ft).to_csv(
        os.path.join(ROOT, "analysis", "free_text_responses.csv"), index=False)
    res["free_text_responses"] = len(ft)

    figures(cases, parts, pair_rows, card_rows, label)
    return res


def figures(cases, parts, pair_rows, card_rows, label):
    fd = os.path.join(ROOT, "figures")

    # 1 — C6 by verifier status
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    vals, ns = [], []
    for st in ("confirmed", "unconfirmed"):
        v = cases.loc[cases["verifier_status"] == st, "c6"].dropna()
        vals.append(v.mean() * 100)
        ns.append((int(v.sum()), int(v.size)))
    bars = ax.bar(["Verifier-confirmed", "Unconfirmed"], vals,
                  color=["#1F618D", "#B03A2E"], width=.55)
    for bar, v, (y, n) in zip(bars, vals, ns):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.5,
                f"{v:.1f}%\n({y}/{n})", ha="center", fontsize=9)
    ax.set_ylim(0, 100)
    ax.set_ylabel('C6 — "I would act on this on the shop floor" (%)')
    ax.set_title("Behavioural intention by verifier status", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, "fig1_c6_by_verifier_status.png"), dpi=200)
    plt.close(fig)

    # 2 — per-pair differences
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    pr = [r for r in pair_rows if r["difference"] is not None]
    y = np.arange(len(pr))
    d = [r["difference"] for r in pr]
    ax.axvline(0, color="#555", lw=1)
    ax.hlines(y, 0, d, color="#7FB3D5", lw=2)
    ax.plot(d, y, "o", color="#1F618D", ms=7)
    ax.set_yticks(y)
    ax.set_yticklabels([f"pair {r['pair']}  ({r['true_class']})" for r in pr], fontsize=9)
    ax.set_xlabel("Mean C1–C5:  confirmed − unconfirmed  (Likert points)")
    ax.set_title(f"Per-pair difference — mean {np.mean(d):+.2f}", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, "fig3_matched_pair_differences.png"), dpi=200)
    plt.close(fig)

    # 3 — per card, coloured by status
    fig, ax = plt.subplots(figsize=(9.2, 4.2))
    cr = sorted(card_rows, key=lambda r: r["mean_c1_c5"])
    x = np.arange(len(cr))
    cols = ["#1F618D" if r["verifier_status"] == "confirmed" else "#B03A2E" for r in cr]
    ax.bar(x, [r["mean_c1_c5"] for r in cr], color=cols, width=.66)
    ax.set_xticks(x)
    ax.set_xticklabels([f"#{r['test_index']}\n{r['true_label'][:4]}" for r in cr],
                       fontsize=8)
    ax.set_ylim(1, 5)
    ax.set_ylabel("Mean C1–C5")
    ax.set_xlabel("Case card (test-split index)")
    ax.set_title("Rating by card — blue = verifier-confirmed, red = unconfirmed",
                 fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, "fig2_ratings_by_card.png"), dpi=200)
    plt.close(fig)

    # 4 — scales
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.4))
    blocks = [("Explanation (E1–E8)", E_ITEMS),
              ("Trust (T1–T7, reversed)",
               [t + "_rev" if t in T_REVERSE else t for t in T_COMPOSITE]),
              ("Adoption (A1–A5)", A_ITEMS)]
    for ax, (title, items) in zip(axes, blocks):
        for yy, it in enumerate(items):
            v = parts[it].dropna()
            if v.empty:
                continue
            counts = [int((v == k).sum()) for k in range(1, 6)]
            tot = sum(counts) or 1
            p = [c / tot * 100 for c in counts]
            left = -(p[0] + p[1] + p[2] / 2)
            for i, w in enumerate(p):
                ax.barh(yy, w, left=left, color=PALETTE[i], edgecolor="white", height=.72)
                left += w
        ax.axvline(0, color="#333", lw=1)
        ax.set_yticks(range(len(items)))
        ax.set_yticklabels([i.upper().replace("_REV", " (r)") for i in items], fontsize=8)
        ax.invert_yaxis()
        ax.set_xlabel("% of participants")
        ax.set_title(title, fontsize=10)
        ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, "fig4_scale_distributions.png"), dpi=200)
    fig.savefig(os.path.join(fd, "fig4_scale_distributions.pdf"))
    plt.close(fig)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data", "responses.xlsx")
    label = sys.argv[2] if len(sys.argv) > 2 else "real"
    res = analyse(path, label)
    out = os.path.join(ROOT, "analysis", "results.json")
    json.dump(res, open(out, "w"), indent=2, ensure_ascii=False)

    print(f"\n══ {label} — matched-pair design as administered ══")
    print(f"participants {res['n_participants']}   case responses "
          f"{res['n_case_responses']}   orders {res['card_orders']}")
    m = res["mean_c_by_status"]
    print(f"\nmean C1–C5   confirmed {m['confirmed']}  unconfirmed {m['unconfirmed']}  "
          f"diff {m['difference']:+}")
    c = res["c6_would_act"]
    print(f"\nC6 would act:")
    print(f"  confirmed    {c['confirmed']['proportion']:.1%} "
          f"({c['confirmed']['n_yes']}/{c['confirmed']['n_total']})")
    print(f"  unconfirmed  {c['unconfirmed']['proportion']:.1%} "
          f"({c['unconfirmed']['n_yes']}/{c['unconfirmed']['n_total']})")
    print(f"  overall      {c['overall']['proportion']:.1%}")
    if "pair_level_wilcoxon" in res:
        w = res["pair_level_wilcoxon"]
        print(f"\npair-level Wilcoxon: W={w['statistic']}, p={w['p_value']}, "
              f"n={w['n_pairs']}, mean diff {w['mean_difference']:+}")
    print("\nper pair (confirmed − unconfirmed):",
          {r["pair"]: r["difference"] for r in res["per_pair"]})
    pe = res["position_effect"]
    print(f"\nposition r={pe['correlation_position_vs_mean_c']} "
          f"within orders {pe['correlation_within_each_order']}")
    print(f"explanation satisfaction {res['explanation_satisfaction_mean']}  "
          f"trust {res['trust_composite_mean']}  ICC {res['inter_rater_icc2k']}")
    print(f"alpha {res['cronbach_alpha']}")
    print("->", out)


if __name__ == "__main__":
    main()
