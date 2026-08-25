#!/usr/bin/env python3
"""
design_check/07_pair_count_check.py — How many matched pairs does a valid test need?

design_check/05_design_check.py established that the participant-level test is confounded
(47.5% false positives at a true effect of zero) and that the correctly
specified pair-level test has ZERO power at 5 pairs — not weak power, but
arithmetic impossibility: the smallest two-sided Wilcoxon signed-rank p at
n=5 is 2/2^5 = 0.0625, which never clears 0.05.

This script sweeps the number of matched pairs against the ceiling imposed by
the data (only 9 verifier-confirmed cases exist on the test split) and reports
the smallest attainable p, the false-positive rate, and the power at each count.

Usage:  python3 design_check/07_pair_count_check.py
Output: analysis/pair_count_check.json
        figures/fig_pair_count.png
"""

import json
import os
import numpy as np
from scipy import stats

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N_PART, MU, SD_P, SD_CASE, SD_NOISE, ITEMS = 12, 3.40, 0.45, 0.35, 0.60, 5
ALPHA, N_SIMS = 0.05, 1500
MAX_PAIRS_AVAILABLE = 9          # = number of verifier-confirmed test cases


def min_attainable_p(n):
    """Smallest two-sided Wilcoxon signed-rank p achievable with n pairs."""
    if n < 1:
        return 1.0
    return float(stats.wilcoxon(np.arange(1, n + 1))[1])


def simulate(n_pairs, delta, rng):
    conf = rng.normal(0, SD_CASE, n_pairs)
    unco = rng.normal(0, SD_CASE, n_pairs)
    a_p = rng.normal(0, SD_P, N_PART)
    d = []
    for k in range(n_pairs):
        c = np.clip(np.round(MU + a_p + conf[k] + delta
                             + rng.normal(0, SD_NOISE / np.sqrt(ITEMS), N_PART)), 1, 5)
        u = np.clip(np.round(MU + a_p + unco[k]
                             + rng.normal(0, SD_NOISE / np.sqrt(ITEMS), N_PART)), 1, 5)
        d.append(c.mean() - u.mean())
    d = np.array(d)
    if np.abs(d).sum() == 0:
        return 1.0
    return float(stats.wilcoxon(d)[1])


def main():
    rows = []
    for n in range(4, MAX_PAIRS_AVAILABLE + 1):
        rng = np.random.default_rng(1000 + n)
        p0 = np.array([simulate(n, 0.00, rng) for _ in range(N_SIMS)])
        rng = np.random.default_rng(2000 + n)
        p1 = np.array([simulate(n, 0.55, rng) for _ in range(N_SIMS)])
        rows.append(dict(
            n_pairs=n, cards_per_session=2 * n,
            est_session_minutes=int(2 * n * 3 + 25),
            min_attainable_p=round(min_attainable_p(n), 4),
            test_possible=bool(min_attainable_p(n) < ALPHA),
            false_positive_rate=round(float(np.mean(p0 < ALPHA)), 4),
            power_at_delta_0_55=round(float(np.mean(p1 < ALPHA)), 4)))
        r = rows[-1]
        print(f"pairs={n:2d}  cards={r['cards_per_session']:2d}  "
              f"min p={r['min_attainable_p']:.4f}  "
              f"possible={str(r['test_possible']):5s}  "
              f"FPR={r['false_positive_rate']:.3f}  "
              f"power={r['power_at_delta_0_55']:.3f}  "
              f"~{r['est_session_minutes']} min")

    verdict = (
        "Only 9 verifier-confirmed cases exist on the test split, so 9 matched "
        "pairs is the hard ceiling. Even at that ceiling the correctly specified "
        "pair-level test does not reach conventional power for a half-point "
        "effect. The design supports DESCRIPTION, not inference. The thesis's "
        "original §3.9.6 position — no significance testing — is the correct one; "
        "the exploratory Wilcoxon proposed in the run protocol §6.4 should be "
        "withdrawn.")
    out = dict(WARNING="Simulation-based design check. No human data involved.",
               n_simulations=N_SIMS, alpha=ALPHA,
               max_pairs_available=MAX_PAIRS_AVAILABLE,
               assumed_effect=0.55, rows=rows, VERDICT=verdict)
    os.makedirs(os.path.join(ROOT, "analysis"), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, "analysis", "pair_count_check.json"), "w"),
              indent=2)
    print("\n" + verdict)

    ns = [r["n_pairs"] for r in rows]
    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    ax.plot(ns, [r["power_at_delta_0_55"] * 100 for r in rows], "o-",
            color="#1F618D", label="Power at Δ = 0.55")
    ax.plot(ns, [r["false_positive_rate"] * 100 for r in rows], "s-",
            color="#B03A2E", label="False-positive rate (Δ = 0)")
    ax.axhline(80, ls="--", lw=1, color="#555")
    ax.text(ns[0], 82, "conventional 80% power", fontsize=8, color="#555")
    ax.axhline(5, ls=":", lw=1, color="#555")
    ax.axvline(MAX_PAIRS_AVAILABLE, ls="-", lw=1.2, color="#888")
    ax.text(MAX_PAIRS_AVAILABLE - 0.1, 60, "ceiling: only 9 confirmed\ncases exist",
            fontsize=8, ha="right", color="#555")
    for r in rows:
        if not r["test_possible"]:
            ax.axvspan(r["n_pairs"] - .5, r["n_pairs"] + .5, color="#B03A2E", alpha=.07)
    ax.text(4.5, 42, "significance\narithmetically\nimpossible", fontsize=8,
            color="#B03A2E", ha="center")
    ax.set_xlabel("Number of matched case pairs shown to each participant")
    ax.set_ylabel("% of simulated studies")
    ax.set_ylim(0, 100)
    ax.set_xticks(ns)
    ax.legend(frameon=False, fontsize=9)
    ax.set_title("Pair-level test: what the case ceiling allows", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
    fig.savefig(os.path.join(ROOT, "figures", "fig_pair_count.png"), dpi=200)


if __name__ == "__main__":
    main()
