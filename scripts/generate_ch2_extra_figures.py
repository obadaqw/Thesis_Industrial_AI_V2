"""
generate_ch2_extra_figures.py — seven additional Chapter 2 conceptual figures.

DRAFTS for review, not yet cited anywhere in the thesis text. Same convention
as generate_conceptual_figures.py: structural/conceptual diagrams only, no
measured values, drawn in the thesis's house style (reused directly from that
script) so they drop in without a style mismatch if adopted.

Outputs (PNG + PDF at 300 DPI), all under thesis_assets/figures/ch2/:
  fig_ch2_process_cycle
  fig_ch2_quality_classes
  fig_ch2_xai_taxonomy
  fig_ch2_positioning_ladder
  fig_ch2_muaz_comparison
  fig_ch2_concept_drift
  fig_ch2_cf_desiderata

Usage:
    python scripts/generate_ch2_extra_figures.py
"""

import os
import sys
import math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_conceptual_figures import (  # noqa: E402
    FIG, BLUE, BLUE_F, ORANGE, ORNG_F, GREEN, GRN_F, GREY, BAND, VERM, SKY,
    box, diamond, arrow, save, plt, np, Rectangle, Ellipse, Circle,
)

MAROON = "#CC79A7"
MAROON_F = "#F5E1EC"


# ============================================================ 1. Injection molding cycle
def fig_process_cycle():
    fig, ax = plt.subplots(figsize=(7.2, 7.2))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    ax.set_aspect("equal")

    cx, cy, R = 50, 50, 32
    stages = [
        ("1. Plasticizing", "melt preparation", "barrel & melt\ntemperature, screw speed"),
        ("2. Injection", "mould filling", "injection velocity\nand pressure"),
        ("3. Packing / Holding", "compensate shrinkage", "holding pressure\nand time"),
        ("4. Cooling", "solidification", "mould temperature,\ncooling time"),
        ("5. Ejection", "part removal", "ejection speed\nand delay"),
    ]
    n = len(stages)
    centers = []
    for i, (title, func, params) in enumerate(stages):
        ang = math.radians(90 - i * 360 / n)
        bx, by = cx + R * math.cos(ang), cy + R * math.sin(ang)
        centers.append((bx, by, ang))

    w, h = 30, 17
    boxes = []
    for (bx, by, ang), (title, func, params) in zip(centers, stages):
        b = box(ax, bx - w / 2, by - h / 2, w, h,
                f"{title}\n{func}", ec=BLUE, fc=BLUE_F, lw=1.1, fs=6.8, weight="bold")
        ax.text(bx, by - h / 2 - 3.5, params, ha="center", va="top",
                fontsize=5.6, color=GREY, linespacing=1.2)
        boxes.append(b)

    # curved arrows around the circle, stage i -> stage i+1 (mod n)
    for i in range(n):
        a0 = math.radians(90 - i * 360 / n - 22)
        a1 = math.radians(90 - (i + 1) * 360 / n + 22)
        r0 = 22
        p0 = (cx + r0 * math.cos(a0), cy + r0 * math.sin(a0))
        p1 = (cx + r0 * math.cos(a1), cy + r0 * math.sin(a1))
        arrow(ax, p0, p1, color="black", lw=1.2, rad=-0.28)

    ax.add_patch(Circle((cx, cy), 3.2, facecolor="white", edgecolor=GREY, lw=1.0, zorder=5))
    ax.text(cx, cy, "cycle\nrepeats", ha="center", va="center", fontsize=5.6,
            color=GREY, linespacing=1.1, zorder=6)

    ax.text(50, 96, "The injection moulding cycle", ha="center", fontsize=8.6, fontweight="bold")

    fig.subplots_adjust(left=0.02, right=0.98, top=0.94, bottom=0.02)
    save(fig, "ch2", "fig_ch2_process_cycle")


# ============================================================ 2. Quality class number line
def fig_quality_classes():
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    def xmap(u0):
        return 8 + (u0 - 0.30) / (0.60 - 0.30) * 84

    thresh = [0.30, 0.40, 0.45, 0.50, 0.60]
    names = ["Waste", "Acceptable", "Target", "Inefficient"]
    colors = [(MAROON, MAROON_F), (GREEN, GRN_F), (GREEN, "#BEE7D6"), (ORANGE, ORNG_F)]

    y0, y1 = 52, 66
    for i in range(4):
        x0, x1 = xmap(thresh[i]), xmap(thresh[i + 1])
        ec, fc = colors[i]
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=fc,
                                edgecolor=ec, linewidth=1.3, zorder=3))
        ax.text((x0 + x1) / 2, y1 + 4, names[i], ha="center", fontsize=7.6,
                fontweight="bold", color=ec, zorder=4)

    for t in thresh[1:-1]:
        x = xmap(t)
        ax.plot([x, x], [y0 - 2, y1 + 1], color="black", lw=0.8, zorder=5)
        ax.text(x, y0 - 5, f"$U_0={t:.2f}$", ha="center", fontsize=6.4, color="black")

    # bracket: conforming (Acceptable + Target)
    bx0, bx1 = xmap(0.40), xmap(0.50)
    by = y0 - 13
    ax.plot([bx0, bx0, bx1, bx1], [by + 2, by, by, by + 2], color=GREEN, lw=1.1, zorder=4)
    ax.text((bx0 + bx1) / 2, by - 5, "conforming", ha="center", fontsize=7.0,
            color=GREEN, fontweight="bold")

    # bracket: non-conforming, under-spec (Waste)
    wx0, wx1 = xmap(0.30), xmap(0.40)
    ax.plot([wx0, wx0, wx1, wx1], [by + 2, by, by, by + 2], color=MAROON, lw=1.1, zorder=4)
    ax.text((wx0 + wx1) / 2, by - 8,
            "non-conforming\n(under-spec, defect)", ha="center", fontsize=6.2,
            color=MAROON, linespacing=1.25)

    # bracket: non-conforming, over-spec (Inefficient)
    ix0, ix1 = xmap(0.50), xmap(0.60)
    ax.plot([ix0, ix0, ix1, ix1], [by + 2, by, by, by + 2], color=ORANGE, lw=1.1, zorder=4)
    ax.text((ix0 + ix1) / 2, by - 8,
            "non-conforming\n(over-spec, inefficient)", ha="center", fontsize=6.2,
            color=ORANGE, linespacing=1.25)

    ax.text(50, 92,
            "Classes are ordinal in $U_0$ but not monotonic in desirability —\n"
            "Inefficient is over-performance, not the same kind of defect as Waste",
            ha="center", fontsize=6.8, style="italic", color="black", linespacing=1.35)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.02)
    save(fig, "ch2", "fig_ch2_quality_classes")


# ============================================================ 3. XAI taxonomy, three axes
def fig_xai_taxonomy():
    fig, ax = plt.subplots(figsize=(7.4, 5.4))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    rows = [
        (86, "Intrinsic", "Post-hoc",
         [("S", BLUE, 76, 0), ("L", GREEN, 83, 0), ("C", ORANGE, 90, 0)], None),
        (56, "Model-specific", "Model-agnostic",
         [("S", BLUE, 26, 0), ("L", GREEN, 83, 0), ("C", ORANGE, 90, 0)], None),
        (26, "Local", "Global",
         [("S", BLUE, 50, 0), ("L", GREEN, 14, 0), ("C", ORANGE, 21, 0)],
         "(both, via aggregation)"),
    ]

    for y, left, right, marks, note in rows:
        arrow(ax, (10, y), (90, y), color=GREY, lw=1.1, style="<|-|>")
        ax.text(10, y + 6, left, ha="left", fontsize=7.2, fontweight="bold")
        ax.text(90, y + 6, right, ha="right", fontsize=7.2, fontweight="bold")
        for label, color, x, dy in marks:
            ax.add_patch(Circle((x, y - 7 + dy), 2.6, facecolor="white", edgecolor=color,
                                 linewidth=1.3, zorder=6))
            ax.text(x, y - 7 + dy, label, ha="center", va="center", fontsize=6.2,
                    color=color, fontweight="bold", zorder=7)
        if note is not None:
            sx = [m[2] for m in marks if m[0] == "S"][0]
            ax.text(sx, y - 13, note, ha="center", fontsize=5.4, color=BLUE, style="italic")

    ax.text(50, 97, "How the thesis's explanation methods sit on three taxonomy axes",
            ha="center", fontsize=8.0, fontweight="bold")

    legend_y = 4
    for i, (label, color, name) in enumerate([
        ("S", BLUE, "SHAP (TreeSHAP)"), ("L", GREEN, "LIME"),
        ("C", ORANGE, "Counterfactual search (this thesis)")]):
        lx = 12 + i * 30
        ax.add_patch(Circle((lx, legend_y), 2.2, facecolor="white", edgecolor=color,
                             linewidth=1.2, zorder=6))
        ax.text(lx, legend_y, label, ha="center", va="center", fontsize=5.6,
                color=color, fontweight="bold", zorder=7)
        ax.text(lx + 4, legend_y, name, ha="left", va="center", fontsize=6.0, color="black")

    fig.subplots_adjust(left=0.02, right=0.98, top=0.95, bottom=0.02)
    save(fig, "ch2", "fig_ch2_xai_taxonomy")


# ============================================================ 4. Positioning ladder
def fig_positioning_ladder():
    fig, ax = plt.subplots(figsize=(9.2, 5.6))
    ax.set_xlim(0, 108); ax.set_ylim(0, 100); ax.axis("off")

    steps = [
        ("Lee et al.", "process $\\rightarrow$ quality\nprediction (no XAI)", BLUE, BLUE_F),
        ("Gim & Rhee", "+ SHAP feature\nimportance", BLUE, BLUE_F),
        ("Gim & Turng", "+ optimization\nloop guided by\nexplanations", BLUE, BLUE_F),
        ("Gim et al.\n(IMC-XAI)", "+ counterfactual-\nstyle recipe\nrecommendation", BLUE, BLUE_F),
        ("Muaz et al.", "+ multi-method\ndisagreement\ndiagnosis", GREEN, GRN_F),
        ("THIS THESIS", "+ independent\nsecond-model\nverification of\ncorrectness", ORANGE, ORNG_F),
    ]
    n = len(steps)
    w, dx = 15.5, 16.5
    for i, (name, desc, ec, fc) in enumerate(steps):
        x0 = 3 + i * dx
        y0 = 6 + i * 12.5
        h = 15 + i * 0.6
        weight = "bold" if i == n - 1 else "normal"
        lw = 1.5 if i == n - 1 else 1.0
        box(ax, x0, y0, w, h, f"{name}\n{desc}", ec=ec, fc=fc, lw=lw, fs=6.0, weight=weight)
        if i < n - 1:
            x1 = 3 + (i + 1) * dx
            y1 = 6 + (i + 1) * 12.5
            arrow(ax, (x0 + w, y0 + h * 0.65), (x1, y1 + 3), color="black", lw=1.0)

    last_x0 = 3 + (n - 1) * dx
    last_y0 = 6 + (n - 1) * 12.5
    last_h = 15 + (n - 1) * 0.6
    ax.annotate("remaining gap closed:\ncorrectness verified by an\nindependent model, not just\nagreement between explanation\nmethods",
                xy=(last_x0 + w / 2, last_y0 + last_h), xytext=(last_x0 - 20, last_y0 + last_h + 16),
                fontsize=6.4, color=ORANGE, ha="left", linespacing=1.3,
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.0))

    ax.text(3, 92, "increasingly close precedents →", fontsize=7.0, color=GREY, style="italic")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.97, bottom=0.02)
    save(fig, "ch2", "fig_ch2_positioning_ladder")


# ============================================================ 5. Muaz et al. comparison
def fig_muaz_comparison():
    fig, ax = plt.subplots(figsize=(7.8, 6.6))
    ax.set_xlim(0, 100); ax.set_ylim(0, 120); ax.axis("off")

    lcol_x, rcol_x, colw = 16, 60, 40

    box(ax, lcol_x, 104, colw, 12, "Muaz et al. — closest precedent", ec=GREY, fc="#EDEDED",
        lw=1.1, fs=7.4, weight="bold")
    box(ax, rcol_x, 104, colw, 12, "This thesis", ec=ORANGE, fc=ORNG_F,
        lw=1.3, fs=7.4, weight="bold")

    rows = [
        ("Sensing", "Vision-based image\nsensing of parts",
         "Machine / process\nparameter sensing"),
        ("Deployment\nfocus", "Offline diagnostic\nanalysis",
         "Designed for a\ndeployment-oriented\nworkflow"),
        ("Validation\ncriterion", "Diagnoses disagreement\nbetween XAI methods",
         "Tests whether the\ncounterfactual is CORRECT\nvia an independent second\nmodel"),
    ]
    y_top = 96
    rh = 25
    gap = 5
    for label, left, right in rows:
        y0 = y_top - rh
        ax.text(lcol_x - 2, y0 + rh / 2, label, ha="right", va="center", fontsize=6.8,
                fontweight="bold", color="black", linespacing=1.2)
        box(ax, lcol_x, y0, colw, rh, left, ec=GREY, fc="white", lw=0.9, fs=6.4)
        box(ax, rcol_x, y0, colw, rh, right, ec=ORANGE, fc="#FEF4EC", lw=0.9, fs=6.4)
        y_top = y0 - gap

    ax.text(50, 4, "agreement between explanation methods $\\neq$ correctness of the recommendation",
            ha="center", fontsize=6.8, style="italic", color=ORANGE)

    fig.subplots_adjust(left=0.12, right=0.99, top=0.99, bottom=0.02)
    save(fig, "ch2", "fig_ch2_muaz_comparison")


# ============================================================ 6. Concept drift patterns
def fig_concept_drift():
    fig, axes = plt.subplots(2, 2, figsize=(7.0, 4.8))
    t = np.linspace(0, 10, 400)

    def style(ax, title):
        ax.set_xlim(0, 10); ax.set_ylim(-0.3, 1.3)
        ax.set_xticks([]); ax.set_yticks([])
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.spines["left"].set_color(GREY)
        ax.spines["bottom"].set_color(GREY)
        ax.set_title(title, fontsize=7.6, fontweight="bold", pad=6)

    # sudden
    ax = axes[0, 0]
    y = np.where(t < 5, 0.15, 0.95)
    ax.plot(t, y, color=VERM, lw=1.6)
    ax.axvline(5, color=GREY, lw=0.8, ls=(0, (3, 2)))
    style(ax, "Sudden")

    # gradual
    ax = axes[0, 1]
    y = np.clip((t - 4) / 2, 0, 1) * 0.8 + 0.15
    ax.plot(t, y, color=VERM, lw=1.6)
    ax.axvspan(4, 6, color=BAND, zorder=0)
    style(ax, "Gradual")

    # incremental
    ax = axes[1, 0]
    steps = [0.15, 0.35, 0.55, 0.75, 0.95]
    y = np.zeros_like(t)
    for i, lvl in enumerate(steps):
        y[t >= i * 2] = lvl
    ax.step(t, y, color=VERM, lw=1.6, where="post")
    style(ax, "Incremental")
    ax.set_xlabel("time", fontsize=6.6, color=GREY)

    # recurring
    ax = axes[1, 1]
    y = 0.55 + 0.4 * np.sin(t * 1.3)
    ax.plot(t, y, color=VERM, lw=1.6)
    style(ax, "Recurring")
    ax.set_xlabel("time", fontsize=6.6, color=GREY)

    axes[0, 0].set_ylabel("concept", fontsize=6.6, color=GREY)
    axes[1, 0].set_ylabel("concept", fontsize=6.6, color=GREY)

    fig.suptitle("Patterns of concept drift over time", fontsize=8.6, fontweight="bold", y=1.01)
    fig.text(0.5, -0.04,
             "shape of the pattern is independent of whether it reflects real drift ($P(y|X)$ changes)\n"
             "or virtual drift ($P(X)$ changes but $P(y|X)$ stays fixed)",
             ha="center", fontsize=6.4, style="italic", color=GREY, linespacing=1.35)

    fig.subplots_adjust(left=0.08, right=0.98, top=0.88, bottom=0.14, hspace=0.5, wspace=0.15)
    save(fig, "ch2", "fig_ch2_concept_drift")


# ============================================================ 7. Counterfactual desiderata tension
def fig_cf_desiderata():
    fig, ax = plt.subplots(figsize=(6.8, 9.4))
    ax.set_xlim(0, 100); ax.set_ylim(-22, 122); ax.axis("off")
    ax.set_aspect("equal")

    cx, cy, R = 50, 68, 24
    labels = ["Validity", "Proximity", "Sparsity", "Plausibility", "Actionability"]
    n = len(labels)
    pts = []
    for i, lab in enumerate(labels):
        ang = math.radians(90 - i * 360 / n)
        px, py = cx + R * math.cos(ang), cy + R * math.sin(ang)
        pts.append((px, py))

    poly_pts = pts + [pts[0]]
    xs = [p[0] for p in poly_pts]
    ys = [p[1] for p in poly_pts]
    ax.plot(xs, ys, color=GREY, lw=1.1, zorder=2)

    for (px, py), lab in zip(pts, labels):
        lx = cx + (R + 14) * (px - cx) / R
        ly = cy + (R + 14) * (py - cy) / R
        ax.add_patch(Circle((px, py), 2.4, facecolor=BLUE, edgecolor="black", lw=0.8, zorder=4))
        ax.text(lx, ly, lab, ha="center", va="center", fontsize=7.6, fontweight="bold", zorder=5)

    def idx(name):
        return labels.index(name)

    tensions = [
        ("Proximity", "Plausibility", "solid",
         "closer to $x$ can mean straying from the real conforming manifold"),
        ("Sparsity", "Validity", (0, (4, 2)),
         "changing fewer features can fail to reach the target class at all"),
        ("Actionability", "Proximity", (0, (1, 1.6)),
         "only-adjustable features may not lie on the shortest path to $x'$"),
    ]
    for a, b, ls, text in tensions:
        pa, pb = pts[idx(a)], pts[idx(b)]
        ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color=ORANGE, lw=1.3, ls=ls, zorder=3)

    ax.text(50, 118, "Tensions among counterfactual desiderata", ha="center",
            fontsize=8.4, fontweight="bold")

    ly = 27
    for a, b, ls, text in tensions:
        ax.plot([4, 14], [ly, ly], color=ORANGE, lw=1.5, ls=ls, zorder=3)
        ax.text(17, ly, f"{a} $\\leftrightarrow$ {b}:", fontsize=6.6, fontweight="bold",
                color=ORANGE, ha="left", va="center")
        ax.text(17, ly - 4.5, text, fontsize=6.2, color="black", ha="left", va="center",
                linespacing=1.3, wrap=True)
        ly -= 11

    ax.text(50, -12, "no single recipe satisfies all five simultaneously — the tier cascade (Ch.3)\n"
                      "is one way of choosing an explicit trade-off order",
            ha="center", fontsize=6.4, style="italic", color=GREY, linespacing=1.3)

    fig.subplots_adjust(left=0.02, right=0.98, top=0.97, bottom=0.05)
    save(fig, "ch2", "fig_ch2_cf_desiderata")


def main():
    fig_process_cycle()
    fig_quality_classes()
    fig_xai_taxonomy()
    fig_positioning_ladder()
    fig_muaz_comparison()
    fig_concept_drift()
    fig_cf_desiderata()


if __name__ == "__main__":
    main()
