#!/usr/bin/env python3
"""
16_fig_table_425_reconciled.py — Table 4.25 and Figure 4.16 material: Likert
response distribution for C1-C5, by real verifier status (reconciled).

Reads analysis/table_items_by_status_RECONCILED.csv (written by
15_reanalyze_reconciled.py) and produces the diverging stacked bar chart.
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
matplotlib.rcParams["pdf.fonttype"] = 42

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PALETTE = ["#B03A2E", "#D98880", "#BDC3C7", "#7FB3D5", "#1F618D"]


def main():
    df = pd.read_csv(os.path.join(ROOT, "analysis", "table_items_by_status_RECONCILED.csv"))
    df = df[df["status"] != "ALL"]
    items = df["item"].unique().tolist()

    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    rows = []
    for it in items:
        for st in ("unconfirmed", "confirmed"):  # confirmed drawn last -> top
            r = df[(df["item"] == it) & (df["status"] == st)].iloc[0]
            rows.append((it, st, r))

    labels, yticks = [], []
    for yy, (it, st, r) in enumerate(rows):
        counts = [r[f"n_{k}"] for k in range(1, 6)]
        tot = sum(counts) or 1
        p = [c / tot * 100 for c in counts]
        left = -(p[0] + p[1] + p[2] / 2)
        for i, w in enumerate(p):
            ax.barh(yy, w, left=left, color=PALETTE[i], edgecolor="white", height=.78)
            left += w
        labels.append(f"{it.split('  ')[0]} — {st}")
        yticks.append(yy)

    ax.axvline(0, color="#333", lw=1)
    ax.set_yticks(yticks)
    ax.set_yticklabels(labels, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("% of ratings")
    ax.set_title("Case-rating items (C1–C5) by real verifier status", fontsize=11)
    ax.spines[["top", "right", "left"]].set_visible(False)

    import matplotlib.patches as mpatches
    handles = [mpatches.Patch(color=PALETTE[i], label=lbl) for i, lbl in
               enumerate(["1 Strongly disagree", "2", "3", "4", "5 Strongly agree"])]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.12),
              ncol=5, fontsize=7.5, frameon=False)

    fig.tight_layout()
    out = os.path.join(ROOT, "figures", "fig_c1c5_diverging_RECONCILED.png")
    fig.savefig(out, dpi=200, bbox_inches="tight")
    print("saved", out)
    out_pdf = os.path.join(ROOT, "figures", "fig_c1c5_diverging_RECONCILED.pdf")
    fig.savefig(out_pdf, bbox_inches="tight")
    print("saved", out_pdf)


if __name__ == "__main__":
    main()
