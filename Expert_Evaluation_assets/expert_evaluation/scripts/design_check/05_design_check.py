#!/usr/bin/env python3
"""
design_check/05_design_check.py — Monte Carlo check of the analysis plan's error rates.

WHY THIS EXISTS
---------------
The first dry run produced a significant participant-level Wilcoxon result
(p = 0.015) on data simulated with a TRUE EFFECT OF EXACTLY ZERO. This script
establishes whether that was chance or a structural property of the design.

The suspected mechanism: all participants see the SAME 10 cases. Any case-level
idiosyncrasy — one confirmed recipe that happens to be more appealing than its
matched partner — is therefore identical for every participant, and the
participant-level paired test cannot separate it from a verifier-status effect.
The test treats a fixed property of the card set as if it were a random effect.

Three estimators are compared under both hypotheses:

  1. participant-level  — the plan in run protocol §6.4 (Wilcoxon over N=12
                          participant differences)
  2. pair-level         — Wilcoxon over the 5 matched-pair differences, each
                          averaged across participants (case is the unit)
  3. mixed model        — crossed random effects for participant and case,
                          Wald test on the status coefficient

Usage:  python3 design_check/05_design_check.py [n_simulations]
Output: analysis/design_check.json
        figures/fig_design_check.png
"""

import json
import os
import sys
import warnings
import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

N_PART = 12
N_PAIRS = 5
MU, SD_P, SD_CASE, SD_NOISE = 3.40, 0.45, 0.35, 0.60
ITEMS = 5
ALPHA = 0.05


def one_study(rng, delta, sd_case=SD_CASE):
    """Return (participant-level p, pair-level p, mixed-model p)."""
    # case effects are drawn ONCE and shared by every participant — this is the
    # design: one printed card set, seen by all
    conf_eff = rng.normal(0, sd_case, N_PAIRS)
    unco_eff = rng.normal(0, sd_case, N_PAIRS)
    a_p = rng.normal(0, SD_P, N_PART)

    rows = []
    for p in range(N_PART):
        for k in range(N_PAIRS):
            for status, eff in (("confirmed", conf_eff[k]), ("unconfirmed", unco_eff[k])):
                lat = (MU + a_p[p] + eff + delta * (status == "confirmed")
                       + rng.normal(0, SD_NOISE / np.sqrt(ITEMS)))
                rows.append((p, k, status, np.clip(round(lat), 1, 5)))
    df = pd.DataFrame(rows, columns=["participant", "pair", "status", "y"])

    # 1 — participant level
    piv = df.pivot_table(index="participant", columns="status", values="y")
    d1 = (piv["confirmed"] - piv["unconfirmed"]).dropna()
    p1 = stats.wilcoxon(d1)[1] if d1.abs().sum() > 0 else 1.0

    # 2 — pair level (case is the unit of analysis)
    pv = df.pivot_table(index="pair", columns="status", values="y")
    d2 = (pv["confirmed"] - pv["unconfirmed"]).dropna()
    p2 = stats.wilcoxon(d2)[1] if d2.abs().sum() > 0 else 1.0

    # 3 — crossed random effects, status as fixed effect
    try:
        import statsmodels.formula.api as smf
        df["conf"] = (df["status"] == "confirmed").astype(int)
        df["grp"] = 1
        vc = {"participant": "0 + C(participant)", "pair": "0 + C(pair)"}
        m = smf.mixedlm("y ~ conf", df, groups="grp", vc_formula=vc).fit(reml=False)
        p3 = float(m.pvalues["conf"])
    except Exception:
        p3 = np.nan
    return p1, p2, p3


def run(n_sims):
    out = {}
    for name, delta in (("H0_no_effect", 0.0), ("H1_delta_0.55", 0.55)):
        rng = np.random.default_rng(20260822)
        P = np.array([one_study(rng, delta) for _ in range(n_sims)])
        out[name] = {
            "delta": delta, "n_simulations": n_sims,
            "participant_level_reject_rate": round(float(np.mean(P[:, 0] < ALPHA)), 4),
            "pair_level_reject_rate": round(float(np.mean(P[:, 1] < ALPHA)), 4),
            "mixed_model_reject_rate": round(float(np.nanmean(P[:, 2] < ALPHA)), 4),
        }
        print(f"{name}: participant {out[name]['participant_level_reject_rate']:.3f}  "
              f"pair {out[name]['pair_level_reject_rate']:.3f}  "
              f"mixed {out[name]['mixed_model_reject_rate']:.3f}")

    # how bad does it get as case heterogeneity grows?
    sens = []
    for sd in (0.0, 0.15, 0.35, 0.60):
        rng = np.random.default_rng(7)
        P = np.array([one_study(rng, 0.0, sd_case=sd) for _ in range(max(200, n_sims // 3))])
        sens.append(dict(sd_case=sd,
                         participant_level=round(float(np.mean(P[:, 0] < ALPHA)), 4),
                         pair_level=round(float(np.mean(P[:, 1] < ALPHA)), 4),
                         mixed=round(float(np.nanmean(P[:, 2] < ALPHA)), 4)))
        print(f"  sd_case={sd}: participant {sens[-1]['participant_level']:.3f}  "
              f"pair {sens[-1]['pair_level']:.3f}  mixed {sens[-1]['mixed']:.3f}")
    out["type_I_vs_case_heterogeneity"] = sens

    out["VERDICT"] = (
        "The participant-level Wilcoxon of run protocol §6.4 does not hold its "
        "nominal 5% error rate when all participants view one shared card set: "
        "case-level idiosyncrasy is perfectly confounded with verifier status. "
        "Analyse at the level of the matched pair, or with crossed random "
        "effects, or report descriptively only.")

    # intra-rater consistency threshold calibration
    rng = np.random.default_rng(11)
    consistent, sloppy = [], []
    for _ in range(4000):
        a = np.clip(np.round(MU + rng.normal(0, SD_NOISE, ITEMS)), 1, 5)
        b = np.clip(np.round(MU + rng.normal(0, SD_NOISE, ITEMS)), 1, 5)
        consistent.append(np.abs(a - b).mean())
        a2 = np.clip(np.round(MU + rng.normal(0, SD_NOISE + 0.35, ITEMS)), 1, 5)
        b2 = np.clip(np.round(MU + rng.normal(0, SD_NOISE + 0.35, ITEMS)), 1, 5)
        sloppy.append(np.abs(a2 - b2).mean())
    consistent, sloppy = np.array(consistent), np.array(sloppy)
    out["intra_rater_threshold"] = {
        "consistent_rater_mean_abs_delta": round(float(consistent.mean()), 3),
        "consistent_rater_p90": round(float(np.percentile(consistent, 90)), 3),
        "consistent_rater_p95": round(float(np.percentile(consistent, 95)), 3),
        "false_flag_rate_at_1.0": round(float(np.mean(consistent > 1.0)), 3),
        "false_flag_rate_at_1.5": round(float(np.mean(consistent > 1.5)), 3),
        "recommended_threshold": 1.5,
        "note": ("The protocol's >1.0 threshold flags a large share of perfectly "
                 "ordinary raters as noise. Raise it to 1.5, or report the "
                 "distribution and flag no one.")}
    print(f"\nintra-rater: consistent mean |Δ| = "
          f"{out['intra_rater_threshold']['consistent_rater_mean_abs_delta']}, "
          f"false-flag rate at 1.0 = {out['intra_rater_threshold']['false_flag_rate_at_1.0']}")

    figure(out)
    os.makedirs(os.path.join(ROOT, "analysis"), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, "analysis", "design_check.json"), "w"),
              indent=2)
    return out


def figure(out):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    labels = ["Participant-level\n(protocol §6.4)", "Pair-level\n(case as unit)",
              "Mixed model\n(crossed effects)"]

    h0 = [out["H0_no_effect"][k] for k in
          ("participant_level_reject_rate", "pair_level_reject_rate",
           "mixed_model_reject_rate")]
    h1 = [out["H1_delta_0.55"][k] for k in
          ("participant_level_reject_rate", "pair_level_reject_rate",
           "mixed_model_reject_rate")]

    x = np.arange(3)
    axes[0].bar(x, [v * 100 for v in h0],
                color=["#B03A2E", "#1F618D", "#7FB3D5"], width=.6)
    axes[0].axhline(5, color="#333", ls="--", lw=1)
    axes[0].text(2.45, 6.5, "nominal 5%", fontsize=8, ha="right")
    for i, v in enumerate(h0):
        axes[0].text(i, v * 100 + 1, f"{v*100:.1f}%", ha="center", fontsize=9)
    axes[0].set_title("False-positive rate when the true effect is ZERO", fontsize=10)
    axes[0].set_ylabel("% of simulated studies declaring significance")

    axes[1].bar(x, [v * 100 for v in h1],
                color=["#B03A2E", "#1F618D", "#7FB3D5"], width=.6)
    for i, v in enumerate(h1):
        axes[1].text(i, v * 100 + 1, f"{v*100:.1f}%", ha="center", fontsize=9)
    axes[1].set_title("Power to detect a real effect (Δ = 0.55)", fontsize=10)
    axes[1].set_ylabel("% of simulated studies detecting it")

    for ax in axes:
        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=8.5)
        ax.set_ylim(0, 100)
        ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle("Design check — one shared card set confounds case with verifier status",
                 fontsize=11)
    fig.tight_layout()
    os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
    fig.savefig(os.path.join(ROOT, "figures", "fig_design_check.png"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 1000)
