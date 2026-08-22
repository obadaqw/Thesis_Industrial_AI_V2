#!/usr/bin/env python3
"""
04_analyze.py — Analysis pipeline for the expert evaluation sub-study.

This is the script that carries over to the real study unchanged. Point it at
the real response CSV and it produces the same tables and figures.

Implements the analysis plan of the run protocol §6:
  §6.2  scoring rules   — T1-T3 reverse-scored; T8 excluded from the composite
  §6.3  primary analysis — descriptive, per-participant paired differences
  §6.4  ONE pre-declared exploratory Wilcoxon signed-rank test
  §6.5  instrument quality — intra-rater consistency, ICC, Cronbach's alpha

Usage:  python3 04_analyze.py <responses.csv> <label>
Output: analysis/results_<label>.json
        analysis/table_4_25_likert_<label>.csv
        analysis/table_4_26_paired_<label>.csv
        figures/fig_paired_<label>.png
        figures/fig_diverging_<label>.png
        figures/fig_c6_<label>.png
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
M = json.load(open(os.path.join(ROOT, "data", "cases_master.json")))
BY_UID = {c["uid"]: c for c in M["cards"]}
VERSIONS = M["booklet_versions"]

CASE_ITEMS = ["c1", "c2", "c3", "c4", "c5"]
ITEM_LABEL = {"c1": "C1 Technically sound", "c2": "C2 Implementable",
              "c3": "C3 Change size appropriate", "c4": "C4 Right parameters",
              "c5": "C5 Would fix the defect"}
E_ITEMS = [f"e{i}" for i in range(1, 9)]
T_ITEMS = [f"t{i}" for i in range(1, 9)]
T_REVERSE = ["t1", "t2", "t3"]          # distrust items (Jian et al.)
T_COMPOSITE = ["t1", "t2", "t3", "t4", "t5", "t6", "t7"]   # t8 = familiarity, excluded
A_ITEMS = [f"a{i}" for i in range(1, 6)]

PALETTE = ["#B03A2E", "#D98880", "#BDC3C7", "#7FB3D5", "#1F618D"]
INTRA_RATER_THRESHOLD = 1.5


# ─────────────────────────────────────────────────────────────────────────────
def long_form(df):
    """One row per (participant, card position) with verifier status attached."""
    recs = []
    for _, r in df.iterrows():
        order = VERSIONS[r["booklet_version"]]
        for pos, uid in enumerate(order, 1):
            card = BY_UID[uid]
            rec = dict(participant=r["participant_code"], position=pos, uid=uid,
                       status=card["status"], pair=card["pair"],
                       repeat_of=card["repeat_of"],
                       is_repeat=bool(card["repeat_of"]),
                       true_label=card["case"]["true_label"])
            for it in CASE_ITEMS:
                v = r.get(f"case{pos}_{it}", "")
                rec[it] = float(v) if str(v).strip() not in ("", "nan") else np.nan
            c6 = str(r.get(f"case{pos}_c6", "")).strip().lower()
            rec["c6"] = 1 if c6 == "yes" else (0 if c6 == "no" else np.nan)
            rec["mean_c"] = np.nanmean([rec[i] for i in CASE_ITEMS]) \
                if not all(np.isnan(rec[i]) for i in CASE_ITEMS) else np.nan
            recs.append(rec)
    return pd.DataFrame(recs)


def score_blocks(df):
    """Apply §6.2 scoring rules to the E / T / A blocks."""
    out = df.copy()
    for it in T_REVERSE:
        out[it + "_rev"] = 6 - out[it].astype(float)
    out["trust_composite"] = out[[t + "_rev" if t in T_REVERSE else t
                                  for t in T_COMPOSITE]].astype(float).mean(axis=1)
    out["explanation_satisfaction"] = out[E_ITEMS].astype(float).mean(axis=1)
    return out


def cronbach_alpha(X):
    X = np.asarray(X, dtype=float)
    X = X[~np.isnan(X).any(axis=1)]
    k = X.shape[1]
    if X.shape[0] < 3 or k < 2:
        return None
    v_items = X.var(axis=0, ddof=1).sum()
    v_total = X.sum(axis=1).var(ddof=1)
    return float(k / (k - 1) * (1 - v_items / v_total))


def icc2k(matrix):
    """ICC(2,k) — average-measures, two-way random effects, absolute agreement.
    matrix: rows = cases, cols = raters."""
    X = np.asarray(matrix, dtype=float)
    X = X[:, ~np.isnan(X).all(axis=0)]
    X = X[~np.isnan(X).any(axis=1)]
    n, k = X.shape
    if n < 2 or k < 2:
        return None
    grand = X.mean()
    ms_r = k * ((X.mean(axis=1) - grand) ** 2).sum() / (n - 1)
    ms_c = n * ((X.mean(axis=0) - grand) ** 2).sum() / (k - 1)
    ms_e = ((X - X.mean(axis=1, keepdims=True) - X.mean(axis=0, keepdims=True)
             + grand) ** 2).sum() / ((n - 1) * (k - 1))
    denom = ms_r + (ms_c - ms_e) / n
    return float((ms_r - ms_e) / denom) if denom else None


# ─────────────────────────────────────────────────────────────────────────────
def load_responses(path):
    """Accept either the data-entry workbook (.xlsx) or a wide CSV."""
    if str(path).lower().endswith((".xlsx", ".xlsm")):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from workbook_io import read_workbook
        return read_workbook(path).astype(str).replace("nan", "")
    return pd.read_csv(path, dtype=str)


def analyse(csv_path, label):
    raw = load_responses(csv_path)
    raw = score_blocks(raw)
    lf = long_form(raw)
    scored = lf[~lf["is_repeat"]]          # repeats excluded from the primary analysis

    res = {
        "SOURCE_FILE": os.path.basename(csv_path),
        "label": label,
        "n_participants": int(raw.shape[0]),
        "n_case_responses": int(scored["mean_c"].notna().sum()),
        "roles": raw["role"].value_counts().to_dict(),
        "experience": raw["experience_band"].value_counts().to_dict(),
        "language_read": raw["language_read"].value_counts().to_dict(),
        "booklet_versions": raw["booklet_version"].value_counts().to_dict(),
        "mean_duration_min": float(pd.to_numeric(raw["duration_min"]).mean()),
    }

    # ── §6.3.1-2 per-item distributions and paired differences ──────────────
    dist_rows, paired_rows = [], []
    for it in CASE_ITEMS:
        for st in ("confirmed", "unconfirmed"):
            v = scored.loc[scored["status"] == st, it].dropna()
            counts = v.value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
            dist_rows.append(dict(
                item=ITEM_LABEL[it], status=st, n=int(v.size),
                median=float(v.median()), mean=round(float(v.mean()), 3),
                **{f"n_{i}": int(counts[i]) for i in range(1, 6)}))
        piv = (scored.pivot_table(index="participant", columns="status",
                                  values=it, aggfunc="mean"))
        d = (piv["confirmed"] - piv["unconfirmed"]).dropna()
        paired_rows.append(dict(item=ITEM_LABEL[it], n_participants=int(d.size),
                                mean_diff=round(float(d.mean()), 3),
                                median_diff=round(float(d.median()), 3),
                                n_positive=int((d > 0).sum()),
                                n_negative=int((d < 0).sum()),
                                n_zero=int((d == 0).sum())))
    pd.DataFrame(dist_rows).to_csv(
        os.path.join(ROOT, "analysis", f"table_4_25_likert_{label}.csv"), index=False)
    pd.DataFrame(paired_rows).to_csv(
        os.path.join(ROOT, "analysis", f"table_4_26_paired_{label}.csv"), index=False)
    res["per_item_distribution"] = dist_rows
    res["per_item_paired"] = paired_rows

    # ── §6.4 the pre-declared exploratory test ──────────────────────────────
    # PRIMARY UNIT = THE MATCHED PAIR, not the participant. See design_check.json:
    # every participant sees the same 10 cards, so case idiosyncrasy is perfectly
    # confounded with verifier status and a participant-level test does not hold
    # its nominal error rate. The participant-level figure is computed below for
    # transparency and is explicitly NOT the test.
    piv = scored.pivot_table(index="participant", columns="status",
                             values="mean_c", aggfunc="mean")
    diffs = (piv["confirmed"] - piv["unconfirmed"]).dropna()
    res["overall_mean_confirmed"] = round(float(piv["confirmed"].mean()), 3)
    res["overall_mean_unconfirmed"] = round(float(piv["unconfirmed"].mean()), 3)
    res["paired_differences_by_participant"] = {
        k: round(float(v), 3) for k, v in diffs.items()}

    def wilcox(d, note):
        if d.size < 5 or d.abs().sum() == 0:
            return f"not computed (n={d.size} or zero variance)"
        stat, p = stats.wilcoxon(d, alternative="two-sided")
        r_rb = float(1 - 2 * stat / (d.size * (d.size + 1) / 2))
        return dict(statistic=float(stat), p_value=round(float(p), 4), n=int(d.size),
                    mean_difference=round(float(d.mean()), 3),
                    rank_biserial_r=round(r_rb, 3), note=note)

    pair_piv = scored.pivot_table(index="pair", columns="status",
                                  values="mean_c", aggfunc="mean")
    pair_diffs = (pair_piv["confirmed"] - pair_piv["unconfirmed"]).dropna()
    res["paired_differences_by_case_pair"] = {
        int(k): round(float(v), 3) for k, v in pair_diffs.items()}
    res["PRIMARY_wilcoxon_pair_level"] = wilcox(
        pair_diffs,
        "PRIMARY exploratory test. Unit = matched case pair (n=5). Correctly "
        "specified but very low power; a null result here is uninformative "
        "about small effects and must not be read as evidence of no effect.")
    res["participant_level_wilcoxon_DO_NOT_REPORT_AS_TEST"] = wilcox(
        diffs,
        "CONFOUNDED. Case effects are shared across participants, so this "
        "inflates the false-positive rate (see analysis/design_check.json). "
        "Reported for transparency only.")

    # ── §6.3.3 the behavioural item ─────────────────────────────────────────
    c6 = {}
    for st in ("confirmed", "unconfirmed"):
        v = scored.loc[scored["status"] == st, "c6"].dropna()
        c6[st] = dict(n_yes=int(v.sum()), n_total=int(v.size),
                      proportion=round(float(v.mean()), 3))
    per_p = scored.pivot_table(index="participant", columns="status",
                               values="c6", aggfunc="mean")
    c6["per_participant_difference"] = {
        k: round(float(v), 3) for k, v in
        (per_p["confirmed"] - per_p["unconfirmed"]).dropna().items()}
    c6["difference_in_proportion"] = round(
        c6["confirmed"]["proportion"] - c6["unconfirmed"]["proportion"], 3)
    tbl = np.array([[c6["confirmed"]["n_yes"],
                     c6["confirmed"]["n_total"] - c6["confirmed"]["n_yes"]],
                    [c6["unconfirmed"]["n_yes"],
                     c6["unconfirmed"]["n_total"] - c6["unconfirmed"]["n_yes"]]])
    c6["fisher_exact_p_EXPLORATORY"] = round(float(stats.fisher_exact(tbl)[1]), 4)
    c6["fisher_caveat"] = (
        "Pools multiple responses per participant and so ignores clustering; the "
        "true standard error is larger than this test assumes. Report the "
        "per-participant differences above as the substantive result and treat "
        "this p-value as illustrative only.")
    res["c6_would_act"] = c6

    # ── §6.5 instrument quality ─────────────────────────────────────────────
    consistency = {}
    for pcode, g in lf.groupby("participant"):
        deltas = []
        for _, r in g[g["is_repeat"]].iterrows():
            twin = g[g["uid"] == r["repeat_of"]]
            if twin.empty:
                continue
            a = np.array([r[i] for i in CASE_ITEMS], dtype=float)
            b = np.array([twin.iloc[0][i] for i in CASE_ITEMS], dtype=float)
            m = ~(np.isnan(a) | np.isnan(b))
            if m.any():
                deltas.append(float(np.abs(a[m] - b[m]).mean()))
        if deltas:
            consistency[pcode] = round(float(np.mean(deltas)), 3)
    res["intra_rater_mean_abs_delta"] = consistency
    # Threshold raised from the protocol's 1.0 to 1.5: Monte Carlo shows 1.0
    # flags a large share of ordinary raters (see design_check.json).
    res["intra_rater_threshold"] = INTRA_RATER_THRESHOLD
    res["intra_rater_flagged"] = [k for k, v in consistency.items()
                                  if v > INTRA_RATER_THRESHOLD]

    mat = scored.pivot_table(index="uid", columns="participant", values="mean_c")
    res["inter_rater_icc2k"] = (round(icc2k(mat.values), 3)
                                if icc2k(mat.values) is not None else None)

    res["cronbach_alpha"] = {
        "explanation_E1_E8": (round(cronbach_alpha(raw[E_ITEMS].astype(float)), 3)
                              if raw.shape[0] >= 10 else "n<10, not reported"),
        "trust_T1_T7_reversed": (round(cronbach_alpha(
            raw[[t + "_rev" if t in T_REVERSE else t for t in T_COMPOSITE]]
            .astype(float)), 3) if raw.shape[0] >= 10 else "n<10, not reported"),
        "note": "Indicative only at this sample size."}

    # ── block summaries ─────────────────────────────────────────────────────
    def block(items, frame):
        return {it: dict(median=float(frame[it].astype(float).median()),
                         mean=round(float(frame[it].astype(float).mean()), 2),
                         dist=[int((frame[it].astype(float) == v).sum())
                               for v in range(1, 6)]) for it in items}
    res["explanation_E"] = block(E_ITEMS, raw)
    res["trust_T_raw"] = block(T_ITEMS, raw)
    res["trust_composite_mean"] = round(float(raw["trust_composite"].mean()), 3)
    res["explanation_satisfaction_mean"] = round(
        float(raw["explanation_satisfaction"].mean()), 3)
    res["adoption_A"] = block(A_ITEMS, raw)

    figures(scored, diffs, raw, c6, label)
    return res


# ─────────────────────────────────────────────────────────────────────────────
def figures(scored, diffs, raw, c6, label):
    fig_dir = os.path.join(ROOT, "figures")
    os.makedirs(fig_dir, exist_ok=True)

    # 1 — per-participant paired differences
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    d = diffs.sort_values()
    ax.axvline(0, color="#555", lw=1)
    ax.hlines(range(len(d)), 0, d.values, color="#7FB3D5", lw=2)
    ax.plot(d.values, range(len(d)), "o", color="#1F618D", ms=7)
    ax.set_yticks(range(len(d)))
    ax.set_yticklabels(d.index)
    ax.set_xlabel("Mean C1–C5:  confirmed − unconfirmed  (Likert points)")
    ax.set_title(f"Per-participant paired difference — {label}\n"
                 f"mean {d.mean():+.2f}", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fig_dir, f"fig_paired_{label}.png"), dpi=200)
    plt.close(fig)

    # 2 — diverging stacked bars for E / T / A
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.6))
    blocks = [("Explanation (E1–E8)", E_ITEMS, raw),
              ("Trust (T1–T7 reversed)",
               [t + "_rev" if t in T_REVERSE else t for t in T_COMPOSITE], raw),
              ("Adoption (A1–A5)", A_ITEMS, raw)]
    for ax, (title, items, frame) in zip(axes, blocks):
        for y, it in enumerate(items):
            vals = frame[it].astype(float)
            counts = [int((vals == v).sum()) for v in range(1, 6)]
            total = sum(counts) or 1
            pct = [c / total * 100 for c in counts]
            left = -(pct[0] + pct[1] + pct[2] / 2)
            for i, w in enumerate(pct):
                ax.barh(y, w, left=left, color=PALETTE[i],
                        edgecolor="white", height=0.72)
                left += w
        ax.axvline(0, color="#333", lw=1)
        ax.set_yticks(range(len(items)))
        ax.set_yticklabels([i.upper().replace("_REV", " (r)") for i in items], fontsize=8)
        ax.set_xlabel("% of participants")
        ax.set_title(title, fontsize=10)
        ax.invert_yaxis()
        ax.spines[["top", "right", "left"]].set_visible(False)
    fig.suptitle(f"Likert distributions — {label}", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(fig_dir, f"fig_diverging_{label}.png"), dpi=200)
    plt.close(fig)

    # 3 — C6, the behavioural item
    fig, ax = plt.subplots(figsize=(5.4, 4.0))
    vals = [c6["confirmed"]["proportion"] * 100, c6["unconfirmed"]["proportion"] * 100]
    bars = ax.bar(["Verifier-confirmed", "Unconfirmed"], vals,
                  color=["#1F618D", "#B03A2E"], width=0.55)
    for b, v, k in zip(bars, vals, ("confirmed", "unconfirmed")):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5,
                f"{v:.1f}%\n({c6[k]['n_yes']}/{c6[k]['n_total']})",
                ha="center", fontsize=9)
    ax.set_ylim(0, 100)
    ax.set_ylabel('C6 — "I would act on this on the shop floor" (%)')
    ax.set_title(f"Behavioural intention by verifier status — {label}", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fig_dir, f"fig_c6_{label}.png"), dpi=200)
    plt.close(fig)


def main():
    csv_path = sys.argv[1]
    label = sys.argv[2] if len(sys.argv) > 2 else "run"
    os.makedirs(os.path.join(ROOT, "analysis"), exist_ok=True)
    res = analyse(csv_path, label)
    out = os.path.join(ROOT, "analysis", f"results_{label}.json")
    json.dump(res, open(out, "w"), indent=2)

    print(f"\n══ {label} ══")
    print(f"n = {res['n_participants']} participants, "
          f"{res['n_case_responses']} scored case responses")
    print(f"mean C1–C5   confirmed {res['overall_mean_confirmed']}  "
          f"unconfirmed {res['overall_mean_unconfirmed']}")
    for key, tag in (("PRIMARY_wilcoxon_pair_level", "PRIMARY  (pair-level)"),
                     ("participant_level_wilcoxon_DO_NOT_REPORT_AS_TEST",
                      "confounded (participant-level)")):
        w = res[key]
        if isinstance(w, dict):
            print(f"{tag} n={w['n']}: W={w['statistic']}, p={w['p_value']}, "
                  f"mean diff {w['mean_difference']:+}, r_rb={w['rank_biserial_r']}")
        else:
            print(f"{tag}: {w}")
    c = res["c6_would_act"]
    print(f"C6 would act: confirmed {c['confirmed']['proportion']:.1%} "
          f"({c['confirmed']['n_yes']}/{c['confirmed']['n_total']})  |  "
          f"unconfirmed {c['unconfirmed']['proportion']:.1%} "
          f"({c['unconfirmed']['n_yes']}/{c['unconfirmed']['n_total']})  |  "
          f"Fisher p={c['fisher_exact_p_EXPLORATORY']}")
    print(f"ICC(2,k) across raters: {res['inter_rater_icc2k']}")
    print(f"Intra-rater flagged: {res['intra_rater_flagged'] or 'none'}")
    print(f"Explanation satisfaction mean {res['explanation_satisfaction_mean']}  |  "
          f"trust composite mean {res['trust_composite_mean']}")
    print("->", out)


if __name__ == "__main__":
    main()
