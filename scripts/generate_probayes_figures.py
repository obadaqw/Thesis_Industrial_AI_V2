#!/usr/bin/env python3
"""
generate_probayes_figures.py
============================
Figures for the external-validity probe (§5.5.x).

Follows the project figure convention: serif fonts, 300 DPI, white background,
black text, Okabe-Ito colour accents, PNG + PDF emitted side by side.

Inputs
------
  thesis_assets/data/probayes_replication.json   (scripts/replicate_probayes.py)
  thesis_assets/data/threshold_sweep.json        (existing thesis sweep artefact)

The thesis sweep artefact must supply, for each tau in the thesis sweep, the
keys `tau`, `resolution`, `confirmation`. If its schema differs, adapt
`load_thesis_sweep` — do NOT hard-code values here.

Outputs
-------
  thesis_assets/figures/ch5/fig_probayes_structure.{png,pdf}
  thesis_assets/figures/ch5/fig_probayes_gap.{png,pdf}
  thesis_assets/figures/ch5/fig_probayes_sweep.{png,pdf}
  thesis_assets/figures/ch5/fig_probayes_design_points.{png,pdf}

Usage
-----
    python scripts/generate_probayes_figures.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

# ------------------------------------------------------------------ style
OKABE_ITO = {
    "blue": "#0072B2",
    "orange": "#E69F00",
    "green": "#009E73",
    "vermillion": "#D55E00",
    "sky": "#56B4E9",
    "purple": "#CC79A7",
    "yellow": "#F0E442",
    "grey": "#999999",
}

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Times New Roman", "Nimbus Roman"],
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "text.color": "black",
    "axes.labelcolor": "black",
    "axes.edgecolor": "black",
    "xtick.color": "black",
    "ytick.color": "black",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#DDDDDD",
    "grid.linewidth": 0.5,
    "grid.alpha": 0.8,
})

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "thesis_assets" / "data"
# ch5, not ch4 — this probe is reported in Chapter 5 (§5.5), not Chapter 4.
# Matches the existing thesis_assets/figures/ch3//ch4/ per-chapter convention.
FIGS = ROOT / "thesis_assets" / "figures" / "ch5"
FIGS.mkdir(parents=True, exist_ok=True)


def save(fig, stem: str) -> None:
    for ext in ("png", "pdf"):
        fig.savefig(FIGS / f"{stem}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"  wrote {stem}.png / {stem}.pdf")


def load_thesis_sweep() -> list[dict] | None:
    """Read the thesis threshold sweep.

    thesis_assets/data/threshold_sweep.json does not exist in this
    repository — the real artefact is models/tier_sensitivity_test.json,
    whose `records` array mixes a threshold sweep (5 rows, "sweep":
    "threshold") with an iteration-budget sweep (3 rows, "sweep":
    "iteration_budget") at fixed threshold; only the former is the series
    this figure needs. Field names also differ (`confidence_threshold`,
    `resolution_rate`, `validator_rate` rather than `tau`, `resolution`,
    `confirmation`). Returns None if unavailable.
    """
    p = ROOT / "models" / "tier_sensitivity_test.json"
    if not p.exists():
        print(f"  NOTE: {p} not found — thesis series omitted from sweep figure.")
        return None
    raw = json.loads(p.read_text())
    records = raw.get("records", raw) if isinstance(raw, dict) else raw
    out = []
    for r in records:
        if r.get("sweep") == "threshold" and "confidence_threshold" in r:
            out.append({"tau": float(r["confidence_threshold"]),
                        "resolution": float(r["resolution_rate"]),
                        "confirmation": float(r["validator_rate"])})
    if not out:
        raise KeyError("models/tier_sensitivity_test.json present but no "
                       "threshold-sweep records found — adapt load_thesis_sweep().")
    return sorted(out, key=lambda r: r["tau"])


def load_probayes() -> dict:
    pb = json.loads((DATA / "probayes_replication.json").read_text())
    # tolerate both the provisional schema and the one emitted by
    # scripts/replicate_probayes.py
    ds = pb.setdefault("dataset", {})
    aliases = {"n_points": ("n_points", "n_experimental_points"),
               "n_nonconforming_points": ("n_nonconforming_points",),
               "n_conforming_points": ("n_conforming_points",)}
    for canon, names in aliases.items():
        if canon not in ds:
            for nm in names:
                if nm in ds:
                    ds[canon] = ds[nm]
                    break
    if "n_conforming_points" not in ds and {"n_points", "n_nonconforming_points"} <= ds.keys():
        ds["n_conforming_points"] = ds["n_points"] - ds["n_nonconforming_points"]
    missing = {"n_rows", "n_points", "n_nonconforming_points"} - ds.keys()
    if missing:
        raise KeyError(f"probayes_replication.json missing dataset keys: {sorted(missing)}")

    # scripts/replicate_probayes.py's actual output has no `headline_comparison`
    # or `design_point_level` block (those were specific to the old provisional
    # schema) — derive both from `sweep` (this script's real per-tau output)
    # and the real thesis sweep, at tau=0.55, rather than requiring a
    # precomputed block that nothing produces.
    default = next((r for r in pb.get("sweep", []) if abs(r["tau"] - 0.55) < 1e-9), None)
    if "headline_comparison" not in pb and default is not None:
        thesis = load_thesis_sweep()
        thesis_default = next((r for r in (thesis or []) if abs(r["tau"] - 0.55) < 1e-9), None)
        if thesis_default is not None:
            # "confirmation" (thesis: validator_rate) is already confirmed-of-
            # resolved for the thesis side; use the matching conf_given_res
            # field for ProBayes rather than the raw confirmed-of-all-flagged
            # field, so both bars/gaps compare like with like. The two are
            # numerically identical only where resolution=100%.
            pb["headline_comparison"] = {
                "thesis_resolution": thesis_default["resolution"],
                "thesis_confirmation": thesis_default["confirmation"],
                "thesis_gap_pp": (thesis_default["resolution"] - thesis_default["confirmation"]) * 100,
                "probayes_resolution": default["resolution"],
                "probayes_confirmation": default["conf_given_res"],
                "probayes_gap_pp": (default["resolution"] - default["conf_given_res"]) * 100,
            }
    if "design_point_level" not in pb and default is not None:
        pb["design_point_level"] = {
            "points_with_confirmation": default.get("points_with_confirmation"),
            "n_points": default.get("n_points"),
            "wilson_ci_95": default.get("design_point_wilson_ci_95"),
        }
    return pb


# ================================================================ figure 1
def fig_structure(pb: dict) -> None:
    """Two panels: label purity, and the collapse of effective sample size."""
    ds = pb["dataset"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.9))

    # --- panel (a): every design point is label-pure
    n_nc = ds["n_nonconforming_points"]
    n_c = ds["n_conforming_points"]
    rng = np.random.default_rng(0)
    y_c = rng.uniform(-0.34, 0.34, n_c)
    y_nc = rng.uniform(-0.34, 0.34, n_nc)
    ax1.scatter(np.zeros(n_c), y_c, s=22, alpha=0.85, facecolor=OKABE_ITO["blue"],
                edgecolor="black", linewidth=0.4, zorder=3,
                label=f"conforming points (n={n_c})")
    ax1.scatter(np.ones(n_nc), y_nc, s=22, alpha=0.85, facecolor=OKABE_ITO["vermillion"],
                edgecolor="black", linewidth=0.4, zorder=3,
                label=f"non-conforming points (n={n_nc})")
    ax1.axvspan(0.12, 0.88, color="#F2F2F2", zorder=0)
    ax1.text(0.5, 0.0, "no design point\nfalls here", ha="center", va="center",
             fontsize=8, color="#666666", style="italic", zorder=2)
    ax1.set_xlim(-0.25, 1.25)
    ax1.set_ylim(-0.46, 0.46)
    ax1.set_yticks([])
    ax1.set_xticks([0, 0.5, 1])
    ax1.set_xticklabels(["0.0", "0.5", "1.0"])
    ax1.set_xlabel("non-conforming rate within design point")
    ax1.set_title("(a) All 47 design points are label-pure", loc="left")
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=1,
               frameon=False, handletextpad=0.4)
    ax1.grid(axis="y", visible=False)

    # --- panel (b): nominal vs effective sample size
    labels = ["Cycles", "Design\npoints", "Non-conf.\npoints", "Points w/\nflagged"]
    vals = [ds["n_rows"], ds["n_points"], ds["n_nonconforming_points"],
            pb.get("protocol", {}).get("n_points_contributing", np.nan)]
    cols = [OKABE_ITO["grey"], OKABE_ITO["sky"], OKABE_ITO["vermillion"],
            OKABE_ITO["orange"]]
    bars = ax2.bar(labels, vals, color=cols, edgecolor="black", linewidth=0.6, width=0.62)
    for b, v in zip(bars, vals):
        if not np.isnan(v):
            ax2.text(b.get_x() + b.get_width() / 2, v * 1.12, f"{int(v)}",
                     ha="center", va="bottom", fontsize=9)
    ax2.set_yscale("log")
    ax2.set_ylim(1, ds["n_rows"] * 4)
    ax2.set_ylabel("count (log scale)")
    ax2.set_title("(b) Nominal versus effective sample size", loc="left")
    ax2.grid(axis="x", visible=False)

    fig.tight_layout()
    save(fig, "fig_probayes_structure")


# ================================================================ figure 2
def fig_gap(pb: dict) -> None:
    """Headline: the resolution/confirmation gap on both datasets."""
    h = pb["headline_comparison"]
    fig, ax = plt.subplots(figsize=(5.4, 3.3))

    groups = ["Road lenses\n(Polenta et al.)", "Warpage shell\n(ProBayes)"]
    res = [h["thesis_resolution"] * 100, h["probayes_resolution"] * 100]
    con = [h["thesis_confirmation"] * 100, h["probayes_confirmation"] * 100]
    gaps = [h["thesis_gap_pp"], h["probayes_gap_pp"]]

    xs = np.arange(len(groups))
    w = 0.32
    ax.bar(xs - w / 2, res, w, color=OKABE_ITO["sky"], edgecolor="black",
           linewidth=0.6, label="self-reported resolution")
    ax.bar(xs + w / 2, con, w, color=OKABE_ITO["vermillion"], edgecolor="black",
           linewidth=0.6, label="independently confirmed")

    for i, (r, c, g) in enumerate(zip(res, con, gaps)):
        ax.annotate("", xy=(i + w / 2 + 0.10, r), xytext=(i + w / 2 + 0.10, c),
                    arrowprops=dict(arrowstyle="<->", lw=0.9, color="black"))
        ax.text(i + w / 2 + 0.16, (r + c) / 2, f"{g:.2f} pp",
                ha="left", va="center", fontsize=9)
        ax.text(i - w / 2, r + 1.8, f"{r:.2f}%", ha="center", fontsize=8)
        ax.text(i + w / 2, c + 1.8, f"{c:.2f}%", ha="center", fontsize=8)

    ax.set_xticks(xs)
    ax.set_xticklabels(groups)
    ax.set_xlim(-0.55, len(groups) - 1 + 0.72)
    ax.set_ylim(0, 118)
    ax.set_yticks(range(0, 101, 20))
    ax.set_ylabel("percentage of non-conforming cycles")
    ax.set_title("Self-reported versus independently validated resolution\n"
                 "at the default acceptance threshold", loc="left")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2)
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    save(fig, "fig_probayes_gap")


# ================================================================ figure 3
def fig_sweep(pb: dict, thesis: list[dict] | None) -> None:
    """Threshold sweep: the frontier on the thesis dataset, absent on ProBayes."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.1), sharey=True)

    if thesis:
        t_tau = [r["tau"] for r in thesis]
        ax1.plot(t_tau, [r["resolution"] * 100 for r in thesis], "o-",
                 color=OKABE_ITO["sky"], mec="black", mew=0.5, label="resolution")
        ax1.plot(t_tau, [r["confirmation"] * 100 for r in thesis], "s--",
                 color=OKABE_ITO["vermillion"], mec="black", mew=0.5,
                 label="confirmation")
    else:
        ax1.text(0.5, 0.5, "threshold_sweep.json\nnot found",
                 transform=ax1.transAxes, ha="center", va="center",
                 fontsize=9, color="#999999", style="italic")
    ax1.set_title("(a) Road lenses — tunable frontier", loc="left")
    ax1.set_xlabel(r"acceptance threshold $\tau$")
    ax1.set_ylabel("percentage of non-conforming cycles")

    s = pb["sweep"]
    p_tau = [r["tau"] for r in s]
    ax2.plot(p_tau, [r["resolution"] * 100 for r in s], "o-",
             color=OKABE_ITO["sky"], mec="black", mew=0.5, label="resolution")
    # conf_given_res (confirmed-of-resolved), not the raw "confirmation"
    # field (confirmed-of-all-flagged) — matches the thesis side's
    # validator_rate convention, and resolution < 100% at every tau but
    # 0.55 here, so the two fields genuinely differ.
    ax2.plot(p_tau, [r["conf_given_res"] * 100 for r in s], "s--",
             color=OKABE_ITO["vermillion"], mec="black", mew=0.5,
             label="confirmation")
    ax2.set_title("(b) Warpage shell — resolution falls,\nconfirmation does not rise to compensate", loc="left")
    ax2.set_xlabel(r"acceptance threshold $\tau$")

    for ax in (ax1, ax2):
        ax.set_ylim(-4, 108)
        ax.set_xlim(0.5, 1.0)
        ax.set_xticks([0.55, 0.65, 0.75, 0.85, 0.95])

    handles = [plt.Line2D([], [], marker="o", ls="-", color=OKABE_ITO["sky"],
                          mec="black", mew=0.5, label="self-reported resolution"),
               plt.Line2D([], [], marker="s", ls="--", color=OKABE_ITO["vermillion"],
                          mec="black", mew=0.5, label="independent confirmation")]
    fig.legend(handles=handles, frameon=False, loc="lower center",
               bbox_to_anchor=(0.5, -0.10), ncol=2)
    fig.tight_layout()
    save(fig, "fig_probayes_sweep")


# ================================================================ figure 4
def fig_design_points(pb: dict) -> None:
    """Where the confirmation rate actually comes from."""
    rows = pb.get("per_design_point_tau_min") or pb.get("per_design_point_tau055")
    if not rows:
        print("  NOTE: no per-design-point block — skipping fig_probayes_design_points.")
        return
    rows = sorted(rows, key=lambda r: r.get("point") or r["design_point"])
    names = [r.get("point") or r["design_point"] for r in rows]
    flagged = [r["flagged"] for r in rows]
    confirmed = [r["confirmed"] for r in rows]

    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ys = np.arange(len(names))
    ax.barh(ys, flagged, color="#E8E8E8", edgecolor="black", linewidth=0.6,
            height=0.62, label="flagged cycles")
    ax.barh(ys, confirmed, color=OKABE_ITO["green"], edgecolor="black",
            linewidth=0.6, height=0.62, label="verifier-confirmed")
    ax.set_yticks(ys)
    ax.set_yticklabels(names, fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xlabel("cycles")

    dp = pb.get("design_point_level", {})
    k = dp.get("points_with_confirmation", sum(1 for c in confirmed if c > 0))
    n = dp.get("n_points", len(rows))
    ci = dp.get("wilson_ci_95")
    sub = f"{k}/{n} design points yield any confirmation"
    if ci:
        sub += f"\n(Wilson 95% CI {ci[0]:.1%}\u2013{ci[1]:.1%})"
    ax.set_title("Confirmation by held-out design point\n" + sub, loc="left")
    ax.set_xlim(0, max(flagged) * 1.06)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.20), ncol=2)
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    save(fig, "fig_probayes_design_points")


def main() -> None:
    pb = load_probayes()
    prov = pb.get("_provenance", {}).get("status", "")
    if "PROVISIONAL" in prov:
        print("  WARNING: results JSON is flagged PROVISIONAL "
              "(reimplemented engine). Regenerate before thesis use.\n")
    print("generating figures:")
    fig_structure(pb)
    fig_gap(pb)
    fig_sweep(pb, load_thesis_sweep())
    fig_design_points(pb)


if __name__ == "__main__":
    main()
