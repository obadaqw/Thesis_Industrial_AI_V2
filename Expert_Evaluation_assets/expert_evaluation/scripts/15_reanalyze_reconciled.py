#!/usr/bin/env python3
"""
15_reanalyze_reconciled.py — re-run the full analysis with verifier_status
taken from the THESIS'S OWN independent verifier (analysis/
verifier_reconciliation.csv, produced by 14_reconcile_verifier.py) instead
of the study package's standalone reimplementation.

This is a fork of 07_analyze.py, not an edit to it: 07_analyze.py's output
remains on record as "verifier status per the reimplementation used to
generate the cards"; this script's output is "verifier status per the
thesis's real independent verifier", which is what §4.8 must report to be
consistent with §4.5.

Four of the twelve cards flip status under the real verifier (see
verifier_reconciliation.csv), which collapses the within-pair contrast for
two of the six matched pairs (both members end up on the same side) and
reverses it for a third (pair 5). The pair-level machinery in 07_analyze.py
assumes exactly one confirmed and one unconfirmed card per pair, so it is
not reused as-is; this script computes pair differences only where a real
contrast still exists and reports the collapsed/reversed pairs explicitly
rather than silently.

Usage:  .venv/Scripts/python.exe 15_reanalyze_reconciled.py
"""
import json
import os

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

RECON = pd.read_csv(os.path.join(ROOT, "analysis", "verifier_reconciliation.csv"))
REAL_STATUS = {
    row.uid: ("confirmed" if row.real_thesis_validator_ok else "unconfirmed")
    for row in RECON.itertuples()
}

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

    cases = cases[ok(cases["participant_code"])].copy()
    cases["card_position"] = num(cases["card_position"])
    for it in CASE_ITEMS:
        cases[it] = num(cases[it])
    cases = cases[cases[CASE_ITEMS].notna().any(axis=1) | cases["c6_would_act"].notna()]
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
    # Real-verifier status, not the reimplementation's.
    cases["verifier_status"] = cases["uid"].map(REAL_STATUS)
    cases["package_status"] = cases["uid"].map(lambda u: BY_UID[u]["status"])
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


def analyse(path):
    parts, cases = load(path)
    os.makedirs(os.path.join(ROOT, "analysis"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)

    res = {
        "SOURCE": os.path.basename(path),
        "NOTE": ("Verifier status is taken from the thesis repository's own "
                 "independent MLP verifier (models/checkpoints/, retrained with "
                 "the exact hyperparameters of src/counterfactual_rca.py), not "
                 "the study package's reimplementation. See "
                 "analysis/verifier_reconciliation.csv. Four of twelve cards "
                 "(C1, U2, C5, U5) flip status relative to the original package "
                 "labels; this collapses the within-pair contrast for pairs 1 "
                 "and 2 (both members now share a status) and reverses it for "
                 "pair 5."),
        "n_participants": int(len(parts)),
        "n_case_responses": int(cases["mean_c"].notna().sum()),
    }

    # ── C1-C5 by item and real status ───────────────────────────────────────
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
        os.path.join(ROOT, "analysis", "table_items_by_status_RECONCILED.csv"), index=False)
    res["per_item"] = rows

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
    res["c6_would_act"] = c6

    # ── pair level — only where a real contrast still exists ───────────────
    pair_rows = []
    for k, g in cases.groupby("pair"):
        statuses = set(g["verifier_status"].unique())
        cg = g[g["verifier_status"] == "confirmed"]
        ug = g[g["verifier_status"] == "unconfirmed"]
        contrast = len(statuses) == 2
        row = dict(
            pair=int(k),
            real_contrast=contrast,
            uids=sorted(g["uid"].unique().tolist()),
            statuses=sorted(statuses),
            true_class=g["true_label"].iloc[0],
        )
        if contrast:
            row.update(dict(
                confirmed_index=int(cg["test_index"].iloc[0]),
                unconfirmed_index=int(ug["test_index"].iloc[0]),
                mean_c_confirmed=round(float(cg["mean_c"].mean()), 3),
                mean_c_unconfirmed=round(float(ug["mean_c"].mean()), 3),
                difference=round(float(cg["mean_c"].mean() - ug["mean_c"].mean()), 3),
                would_act_confirmed=round(float(cg["c6"].mean() * 100), 1),
                would_act_unconfirmed=round(float(ug["c6"].mean() * 100), 1)))
        else:
            row.update(dict(
                confirmed_index=None, unconfirmed_index=None,
                mean_c_confirmed=None, mean_c_unconfirmed=None,
                difference=None, would_act_confirmed=None, would_act_unconfirmed=None,
                NOTE=f"Both cards in this pair are '{sorted(statuses)[0]}' under the "
                     f"real verifier — no within-pair status contrast remains."))
        pair_rows.append(row)
    pair_rows.sort(key=lambda r: r["pair"])
    pd.DataFrame(pair_rows).to_csv(
        os.path.join(ROOT, "analysis", "table_matched_pairs_RECONCILED.csv"), index=False)
    res["per_pair"] = pair_rows

    diffs = pd.Series([r["difference"] for r in pair_rows if r["real_contrast"]]).dropna()
    res["n_pairs_with_real_contrast"] = int(diffs.size)
    if diffs.size >= 5 and diffs.abs().sum() > 0:
        stat, p = stats.wilcoxon(diffs, alternative="two-sided")
        res["pair_level_wilcoxon"] = dict(
            statistic=float(stat), p_value=round(float(p), 4), n_pairs=int(diffs.size),
            mean_difference=round(float(diffs.mean()), 3),
            CAVEAT="Computed over only the pairs retaining a real status contrast.")
    elif diffs.size > 0:
        res["pair_level_wilcoxon"] = dict(
            n_pairs=int(diffs.size), mean_difference=round(float(diffs.mean()), 3),
            CAVEAT=f"Only {diffs.size} pairs retain a contrast under the real verifier "
                   f"— below the n=5 the Wilcoxon needs even to reach its smallest "
                   f"attainable p-value. Reported descriptively only.")

    # ── per card ────────────────────────────────────────────────────────────
    card_rows = []
    for uid, g in cases.groupby("uid"):
        c = BY_UID[uid]["case"]
        cg = g["c6"].dropna()
        card_rows.append(dict(
            uid=uid, verifier_status=REAL_STATUS[uid], package_status=BY_UID[uid]["status"],
            pair=BY_UID[uid]["pair"],
            test_index=c["index"], true_label=c["true_label"],
            predicted_label=c["predicted_label"],
            n_ratings=int(g["mean_c"].notna().sum()),
            mean_c1_c5=round(float(g["mean_c"].mean()), 3),
            **{it: round(float(g[it].mean()), 3) for it in CASE_ITEMS},
            would_act_pct=round(float(cg.mean() * 100), 1) if cg.size else None))
    card_rows.sort(key=lambda r: (r["pair"], r["verifier_status"]))
    pd.DataFrame(card_rows).to_csv(
        os.path.join(ROOT, "analysis", "table_per_card_RECONCILED.csv"), index=False)
    res["per_card"] = card_rows

    # ── regression, real status ──────────────────────────────────────────────
    try:
        import statsmodels.api as sm
        import statsmodels.formula.api as smf
        d = cases.rename(columns={"mean_c": "y", "card_position": "pos",
                                  "participant_code": "pid",
                                  "verifier_status": "status"}).copy()
        d["yes"] = d["c6"]
        st = smf.ols("y ~ C(pid)+pos+status", data=d).fit()
        lg = smf.logit("yes ~ C(pid)+pos+status", data=d.dropna(subset=["yes"])).fit(disp=0)
        res["decomposition"] = {
            "verifier_status_effect_on_ratings": dict(
                coefficient_unconfirmed_minus_confirmed=round(
                    float(st.params["status[T.unconfirmed]"]), 3),
                p=round(float(st.pvalues["status[T.unconfirmed]"]), 3),
                note="Controlling for participant and session position; real verifier status."),
            "verifier_status_effect_on_C6": dict(
                log_odds=round(float(lg.params["status[T.unconfirmed]"]), 3),
                odds_ratio=round(float(np.exp(lg.params["status[T.unconfirmed]"])), 3),
                p=round(float(lg.pvalues["status[T.unconfirmed]"]), 3)),
        }
    except ImportError:
        res["decomposition"] = "statsmodels not installed — skipped"

    figures(cases, card_rows)
    return res


def figures(cases, card_rows):
    fd = os.path.join(ROOT, "figures")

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
    ax.set_title("Behavioural intention by real verifier status", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, "fig1_c6_by_verifier_status_RECONCILED.png"), dpi=200)
    fig.savefig(os.path.join(fd, "fig1_c6_by_verifier_status_RECONCILED.pdf"))
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9.2, 4.2))
    cr = sorted(card_rows, key=lambda r: r["mean_c1_c5"])
    x = np.arange(len(cr))
    cols = ["#1F618D" if r["verifier_status"] == "confirmed" else "#B03A2E" for r in cr]
    ax.bar(x, [r["mean_c1_c5"] for r in cr], color=cols, width=.66)
    ax.set_xticks(x)
    ax.set_xticklabels([f"#{r['test_index']}\n{r['true_label'][:4]}" for r in cr], fontsize=8)
    ax.set_ylim(1, 5)
    ax.set_ylabel("Mean C1–C5")
    ax.set_xlabel("Case card (test-split index)")
    ax.set_title("Rating by card — blue = real-verifier-confirmed, red = unconfirmed",
                 fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(fd, "fig2_ratings_by_card_RECONCILED.png"), dpi=200)
    plt.close(fig)


def main():
    path = os.path.join(ROOT, "data", "responses.xlsx")
    res = analyse(path)
    out = os.path.join(ROOT, "analysis", "results_RECONCILED.json")
    json.dump(res, open(out, "w"), indent=2, ensure_ascii=False)

    print(f"\n== RECONCILED (thesis's own verifier) ==")
    m = res["mean_c_by_status"]
    print(f"mean C1-C5   confirmed {m['confirmed']} (n={m['n_confirmed']})  "
          f"unconfirmed {m['unconfirmed']} (n={m['n_unconfirmed']})  diff {m['difference']:+}")
    c = res["c6_would_act"]
    print(f"C6 would act:  confirmed {c['confirmed']['proportion']:.1%} "
          f"({c['confirmed']['n_yes']}/{c['confirmed']['n_total']})   "
          f"unconfirmed {c['unconfirmed']['proportion']:.1%} "
          f"({c['unconfirmed']['n_yes']}/{c['unconfirmed']['n_total']})   "
          f"overall {c['overall']['proportion']:.1%}")
    print(f"\npairs retaining a real contrast: {res['n_pairs_with_real_contrast']} of 6")
    for r in res["per_pair"]:
        if r["real_contrast"]:
            print(f"  pair {r['pair']}: diff {r['difference']:+}")
        else:
            print(f"  pair {r['pair']}: NO CONTRAST — {r['NOTE']}")
    if "pair_level_wilcoxon" in res:
        print("\nwilcoxon:", res["pair_level_wilcoxon"])
    print("\ndecomposition:", json.dumps(res.get("decomposition"), indent=2))
    print("->", out)


if __name__ == "__main__":
    main()
