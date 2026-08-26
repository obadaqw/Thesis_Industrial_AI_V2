"""
generate_conceptual_figures.py — seven proposed conceptual/explainer figures.

These are DRAFTS for review, not yet cited anywhere in the thesis text. Each
carries no measured values (matching the convention already established by
fig_ch3_system_architecture): they are structural/conceptual diagrams drawn
in the thesis's house style (serif, 300 DPI, white ground, black text,
Okabe-Ito accents) so that, if adopted, they drop in without a style
mismatch.

Outputs (PNG + PDF at 300 DPI):
  thesis_assets/figures/ch1/fig_ch1_circularity_loop
  thesis_assets/figures/ch1/fig_ch1_rq_map
  thesis_assets/figures/ch2/fig_ch2_validation_levels
  thesis_assets/figures/ch3/fig_ch3_tier_cascade_algorithm
  thesis_assets/figures/ch3/fig_ch3_shap_lime_division
  thesis_assets/figures/ch3/fig_ch3_expert_study_design
  thesis_assets/figures/ch5/fig_ch5_unjustified_counterfactual

Usage:
    python scripts/generate_conceptual_figures.py
"""

import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Ellipse, Circle, RegularPolygon

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = {
    "ch1": os.path.join(BASE, "thesis_assets", "figures", "ch1"),
    "ch2": os.path.join(BASE, "thesis_assets", "figures", "ch2"),
    "ch3": os.path.join(BASE, "thesis_assets", "figures", "ch3"),
    "ch5": os.path.join(BASE, "thesis_assets", "figures", "ch5"),
}

# ── House style (mirrors generate_architecture_figure.py) ───────────────────
BLUE   = "#0072B2"
BLUE_F = "#DCEBF5"
ORANGE = "#D55E00"
ORNG_F = "#FAE3D6"
GREEN  = "#009E73"
GRN_F  = "#DDF0EA"
GREY   = "#666666"
BAND   = "#F4F4F4"
VERM   = "#D55E00"
SKY    = "#56B4E9"

plt.rcParams.update({
    "font.family": "serif",
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "figure.facecolor": "white",
    "text.color": "black",
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
})


def box(ax, x, y, w, h, text, ec="black", fc="white", lw=0.9, fs=7.0,
        ls="solid", weight="normal", tc="black", z=4):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0,rounding_size=1.2",
                                facecolor=fc, edgecolor=ec, linewidth=lw,
                                linestyle=ls, zorder=z))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color=tc, fontweight=weight, zorder=z + 1,
            linespacing=1.25)
    return (x, y, w, h)


def diamond(ax, cx, cy, w, h, text, ec="black", fc="white", lw=0.9, fs=6.6, z=4):
    pts = [(cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2), (cx - w / 2, cy)]
    ax.add_patch(plt.Polygon(pts, closed=True, facecolor=fc, edgecolor=ec,
                              linewidth=lw, zorder=z))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, zorder=z + 1,
            linespacing=1.15)
    return (cx, cy, w, h)


def arrow(ax, p1, p2, color="black", lw=1.0, ls="solid", style="-|>",
          rad=0.0, z=6):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=8,
                                 color=color, linewidth=lw, linestyle=ls,
                                 shrinkA=0, shrinkB=0, zorder=z,
                                 connectionstyle=f"arc3,rad={rad}"))


def save(fig, folder, stem):
    os.makedirs(FIG[folder], exist_ok=True)
    for ext in ("png", "pdf"):
        p = os.path.join(FIG[folder], f"{stem}.{ext}")
        fig.savefig(p, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  saved {p}")
    plt.close(fig)


# ============================================================ 1. RQ map
def fig_rq_map():
    fig, ax = plt.subplots(figsize=(6.8, 3.4))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    y = 62
    rq1 = box(ax, 2, y, 20, 22, "RQ1\nClassify\nquality from\nprocess data", fs=6.8)
    rq2 = box(ax, 27, y, 20, 22, "RQ2\nExplain\nSHAP + LIME,\nglobal & local", fs=6.8)
    rq3 = box(ax, 52, y, 20, 22, "RQ3\nRecommend\ncounterfactual\nparameter recipe", fs=6.8)
    rq4 = box(ax, 77, y, 21, 22, "RQ4\nValidate\nindependent\nverifier vs. self-report",
              ec=ORANGE, fc=ORNG_F, lw=1.3, weight="bold", fs=6.8)
    for p_, q_ in ((rq1, rq2), (rq2, rq3), (rq3, rq4)):
        arrow(ax, (p_[0] + p_[2], y + 11), (q_[0], y + 11), lw=1.2)

    ax.text(50, 90, "RQ1–RQ3: can it be built?  (expected: yes)",
            ha="center", fontsize=7.4, color=GREY)
    ax.text(87.5, 90, "RQ4: can it be\nbelieved?\n(not known\nin advance)",
            ha="center", fontsize=6.6, color=ORANGE, linespacing=1.2)

    rq5 = box(ax, 27, 8, 45, 20,
              "RQ5\nIntegrate\ninto a Quality 4.0 / ISO 9001 framework\n"
              "(process capability, traceability, drift, reporting)",
              ec=GREEN, fc=GRN_F, fs=6.8)
    ax.text(50, 48, "artefacts from RQ1–RQ4 feed the deployment layer",
            ha="center", fontsize=6.0, color=GREY)
    arrow(ax, (33, y), (33, 28), color=GREEN, lw=1.1, rad=0.12)
    arrow(ax, (66, y), (66, 28), color=GREEN, lw=1.1, rad=-0.12)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    save(fig, "ch1", "fig_ch1_rq_map")


# ============================================================ 2. Circularity loop
def fig_circularity_loop():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.0))
    for ax in (ax1, ax2):
        ax.set_xlim(0, 78); ax.set_ylim(0, 100); ax.axis("off")
        ax.set_aspect("equal")

    # (a) self-validation loop
    ax1.text(50, 96, "(a)  Self-validation", ha="center", fontsize=8.2, fontweight="bold")
    m = box(ax1, 30, 55, 40, 20, "Model $f$\ngenerates\ncounterfactual $x'$",
            ec=VERM, fc="#FBE4DC", lw=1.2, fs=7.2)
    j = box(ax1, 30, 20, 40, 20, "Same model $f$\njudges $x'$:\n$f(x') = y'$?",
            ec=VERM, fc="#FBE4DC", lw=1.2, fs=7.2)
    arrow(ax1, (50, 55), (50, 40), color=VERM, lw=1.3)
    arrow(ax1, (30, 30), (10, 30), color=VERM, lw=1.3)
    arrow(ax1, (10, 30), (10, 65), color=VERM, lw=1.3)
    arrow(ax1, (10, 65), (30, 65), color=VERM, lw=1.3)
    ax1.text(4, 47.5, "reports\n“valid”", rotation=90, fontsize=6.4,
              color=VERM, ha="center", va="center", linespacing=1.3)
    ax1.text(50, 12, "criterion = objective\n$\\Rightarrow$ self-report, not a test",
              ha="center", fontsize=6.6, color=VERM, linespacing=1.3)

    # (b) independent verification breaks the loop
    ax2.text(50, 96, "(b)  Independent verification", ha="center", fontsize=8.2,
              fontweight="bold")
    m2 = box(ax2, 30, 60, 40, 18, "Model $f$\ngenerates\ncounterfactual $x'$",
             ec=BLUE, fc=BLUE_F, lw=1.2, fs=7.0)
    g2 = box(ax2, 30, 18, 40, 18, "Different model $g$\njudges $x'$:\n$g(x') \\in$ conforming?",
             ec=GREEN, fc=GRN_F, lw=1.2, fs=7.0)
    arrow(ax2, (50, 60), (50, 36), color="black", lw=1.3)
    ax2.text(54, 48, "$g$ took no part\nin generating $x'$", fontsize=6.0,
              color=GREY, ha="left", va="center", linespacing=1.2)
    ax2.text(50, 8, "different family, different seed\n$\\Rightarrow$ a genuine second opinion",
              ha="center", fontsize=6.6, color=GREEN, linespacing=1.3)
    # small "different model" glyph
    ax2.add_patch(Circle((17, 27), 6, facecolor="white", edgecolor=GREEN, lw=1.1, zorder=5))
    ax2.text(17, 27, "$g$", ha="center", va="center", fontsize=8, color=GREEN, zorder=6)
    ax2.add_patch(Circle((17, 69), 6, facecolor="white", edgecolor=BLUE, lw=1.1, zorder=5))
    ax2.text(17, 69, "$f$", ha="center", va="center", fontsize=8, color=BLUE, zorder=6)

    fig.subplots_adjust(left=0.02, right=0.98, top=0.92, bottom=0.05, wspace=0.15)
    save(fig, "ch1", "fig_ch1_circularity_loop")


# ============================================================ 3. Validation levels ladder
def fig_validation_levels():
    fig, ax = plt.subplots(figsize=(7.4, 5.6))
    ax.set_xlim(0, 100); ax.set_ylim(0, 118); ax.axis("off")

    levels = [
        (6, 32, "Level 1 — Distributional grounding", "#8A8A8A", "#F0F0F0",
         "Nearest-neighbour distance, local outlier factor,\nconnectedness to real data (Laugel et al.)",
         "Cheap: one NN query.\nNecessary, but does not\ntest the outcome."),
        (44, 70, "Level 2 — Independent model verification", BLUE, BLUE_F,
         "Second model: different family, different seed,\nno part in generation — THIS THESIS",
         "Moderate: one model fit +\none prediction per\nrecommendation."),
        (82, 108, "Level 3 — Process verification", ORANGE, ORNG_F,
         "Enact the recipe on the machine,\nmeasure the resulting part",
         "Definitive, expensive.\nNot performed here —\nprincipal future work."),
    ]
    w0, w1 = 62, 84
    level2_x0 = None
    for i, (y0, y1, title, ec, fc, desc, cost) in enumerate(levels):
        w = w0 + i * ((w1 - w0) / 2)
        x0 = (94 - w) / 2
        if i == 1:
            level2_x0 = x0
        ax.add_patch(Rectangle((x0, y0), w, y1 - y0, facecolor=fc,
                                edgecolor=ec, linewidth=1.3, zorder=3))
        # divider between title band and description band
        ax.plot([x0, x0 + w], [y1 - 8, y1 - 8], color=ec, linewidth=0.7, zorder=4)
        ax.text(x0 + w / 2, y1 - 4, title, ha="center", va="center", fontsize=7.8,
                fontweight="bold", color=(ec if ec != "#8A8A8A" else "black"), zorder=4)
        ax.text(x0 + w / 2, y0 + (y1 - y0 - 8) / 2, desc, ha="center", va="center",
                fontsize=6.6, color="black", linespacing=1.4, zorder=4)
        ax.text(x0 + w + 3, (y0 + y1) / 2, cost, ha="left", va="center",
                fontsize=6.0, color=GREY, linespacing=1.4)
        if i < 2:
            y0_next = levels[i + 1][0]
            arrow(ax, (50, y1), (50, y0_next), color="black", lw=1.2)

    ax.text(50, 116, "increasing rigour →", ha="center", fontsize=7.0,
            color=GREY, style="italic")
    ax.text(2, 50, "this thesis's\nrecommended\nminimum", fontsize=6.4, color=BLUE,
            ha="left", va="center", linespacing=1.3, fontweight="bold")
    arrow(ax, (14, 55), (level2_x0 + 2, 60), color=BLUE, lw=1.0, rad=-0.3)

    fig.subplots_adjust(left=0.02, right=0.78, top=0.97, bottom=0.02)
    save(fig, "ch2", "fig_ch2_validation_levels")


# ============================================================ 4. Tier cascade algorithm
def fig_tier_cascade():
    fig, ax = plt.subplots(figsize=(7.6, 9.2))
    ax.set_xlim(0, 100); ax.set_ylim(0, 175); ax.axis("off")

    # Start
    box(ax, 35, 165, 30, 8, "Non-conforming cycle $x$\n(scaled space)", fs=6.6)
    d0 = diamond(ax, 50, 150, 34, 14, "Already\naccepted?\n$P(Acc){+}P(Tgt)\\geq0.55$", fs=6.0)
    arrow(ax, (50, 165), (50, 157), lw=1.1)
    box(ax, 74, 145, 22, 10, "Tier 0\nreturn as-is,\nno adjustment", fs=6.2)
    arrow(ax, (67, 150), (74, 150), lw=1.1)
    ax.text(70.5, 152.5, "yes", fontsize=5.8, color=GREY)

    # ---- Tier 1 ----
    ax.text(4, 141, "Tier 1", fontsize=7.6, fontweight="bold", color=BLUE)
    t1a = box(ax, 8, 130, 36, 9, "SHAP: top-5 |value|\nfeatures selected", ec=BLUE, fc=BLUE_F, fs=6.2)
    t1b = box(ax, 8, 118, 36, 9, "LIME sign per feature\n(fallback: SHAP sign, then +1)", ec=BLUE, fc=BLUE_F, fs=6.0)
    t1c = box(ax, 8, 106, 36, 9, "Move all 5 by step 0.02\nin assigned direction; clip [-1,1]", ec=BLUE, fc=BLUE_F, fs=6.0)
    d1 = diamond(ax, 26, 91, 28, 12, "Accepted?", ec=BLUE, fs=6.4)
    d1b = diamond(ax, 26, 75, 28, 12, "iter $<$ 150?", ec=BLUE, fs=6.2)

    arrow(ax, (33, 150), (26, 135.5), lw=1.0, rad=0.12)
    ax.text(34.5, 143, "no", fontsize=5.8, color=GREY)
    arrow(ax, (26, 130), (26, 127), lw=1.0)
    arrow(ax, (26, 118), (26, 115), lw=1.0)
    arrow(ax, (26, 106), (26, 97), lw=1.0)
    arrow(ax, (26, 85), (26, 81), lw=1.0)

    t1r = box(ax, 44, 85, 24, 10, "Return\nTier 1 result", ec=BLUE, fc=BLUE_F, fs=6.4, weight="bold")
    arrow(ax, (40, 91), (44, 90), lw=1.1, color=BLUE)
    ax.text(41.5, 94.5, "yes", fontsize=5.8, color=BLUE)

    # iter<150 outcomes: yes loops back to the move step; no falls through to Tier 2
    arrow(ax, (12, 75), (2, 75), lw=1.0, color=BLUE)
    arrow(ax, (2, 75), (2, 110.5), lw=1.0, color=BLUE)
    arrow(ax, (2, 110.5), (8, 110.5), lw=1.0, color=BLUE)
    ax.text(4.5, 92, "yes — loop", rotation=90, fontsize=5.6, color=BLUE, ha="center")
    arrow(ax, (26, 69), (26, 65), lw=1.1, color=GREY)
    ax.text(30.5, 67, "no (150 iter exhausted)", fontsize=5.5, color=GREY, ha="left")

    # ---- Tier 2 ----
    ax.text(4, 62, "Tier 2", fontsize=7.6, fontweight="bold", color=BLUE)
    t2a = box(ax, 8, 51, 36, 9, "Centroid of 15 nearest\nconforming training samples", ec=BLUE, fc=BLUE_F, fs=6.0)
    t2b = box(ax, 8, 39, 36, 9, "Top-7 features by\nabsolute gap to centroid", ec=BLUE, fc=BLUE_F, fs=6.0)
    t2c = box(ax, 8, 27, 36, 9, "Move toward centroid,\nstep 0.02; clip [-1,1]", ec=BLUE, fc=BLUE_F, fs=6.0)
    d2 = diamond(ax, 26, 12, 28, 13, "Accepted?\n($\\leq$150 iter)", ec=BLUE, fs=6.0)

    arrow(ax, (26, 60), (26, 57), lw=1.0)
    arrow(ax, (26, 51), (26, 48), lw=1.0)
    arrow(ax, (26, 39), (26, 36), lw=1.0)
    arrow(ax, (26, 27), (26, 18.5), lw=1.0)

    t2r = box(ax, 44, 7, 24, 10, "Return\nTier 2 result", ec=BLUE, fc=BLUE_F, fs=6.4, weight="bold")
    arrow(ax, (40, 12), (44, 12), lw=1.1, color=BLUE)
    ax.text(41.5, 15.5, "yes", fontsize=5.8, color=BLUE)

    # ---- Tier 3 (escalate), reached only from Tier 2's "no" ----
    t3 = box(ax, 44, 22, 26, 11, "Tier 3\nescalate — no\nadjustment issued",
             ec=GREY, fc="white", lw=1.0, ls=(0, (3, 2)), fs=6.2)
    arrow(ax, (12, 12), (0, 12), lw=1.0, color=GREY, ls=(0, (3, 2)))
    arrow(ax, (0, 12), (0, 2), lw=1.0, color=GREY, ls=(0, (3, 2)))
    arrow(ax, (0, 2), (80, 2), lw=1.0, color=GREY, ls=(0, (3, 2)))
    arrow(ax, (80, 2), (80, 27.5), lw=1.0, color=GREY, ls=(0, (3, 2)))
    arrow(ax, (80, 27.5), (70, 27.5), lw=1.0, color=GREY, ls=(0, (3, 2)))
    ax.text(4, 15.5, "no", fontsize=5.6, color=GREY, ha="center")

    # ---- Independent verifier, shared exit from both Return boxes ----
    ver = box(ax, 74, 82, 24, 15, "Independent verifier\nMLPClassifier, seed 7\n(no part in the search above)",
              ec=ORANGE, fc=ORNG_F, lw=1.2, fs=6.0, weight="bold")
    arrow(ax, (68, 90), (74, 89), lw=1.1, color=ORANGE)
    arrow(ax, (68, 12), (74, 84), lw=1.1, color=ORANGE, rad=0.2)
    ax.text(72, 45, "accepted\ncounterfactual\n(Tier 1 or Tier 2)", fontsize=5.6,
            color=ORANGE, ha="left", linespacing=1.2)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.995, bottom=0.005)
    save(fig, "ch3", "fig_ch3_tier_cascade_algorithm")


# ============================================================ 5. SHAP/LIME division of labour
def fig_shap_lime_division():
    fig, ax = plt.subplots(figsize=(6.6, 2.6))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    shap = box(ax, 2, 30, 40, 45, "SHAP\n\nWHICH parameters?\n\nTop-5 by |SHAP value|\n(exact TreeSHAP,\ndeterministic)",
               ec=BLUE, fc=BLUE_F, lw=1.2, fs=7.0)
    lime = box(ax, 58, 30, 40, 45, "LIME\n\nWHICH direction?\n\nSign of local linear\ncoefficient\n(fallback: SHAP sign, then +1)",
               ec=GREEN, fc=GRN_F, lw=1.2, fs=7.0)
    combine = diamond(ax, 50, 15, 32, 24, "combined:\nfeature +\ndirection +\nstep", fs=6.0)
    arrow(ax, (22, 30), (40, 19), lw=1.1, color=BLUE)
    arrow(ax, (78, 30), (60, 19), lw=1.1, color=GREEN)
    ax.text(50, 84, "Each method is used only for the quantity it estimates reliably",
            ha="center", fontsize=6.8, color=GREY, style="italic")

    fig.subplots_adjust(left=0.02, right=0.98, top=0.95, bottom=0.02)
    save(fig, "ch3", "fig_ch3_shap_lime_division")


# ============================================================ 6. Expert study design
def fig_expert_study_design():
    fig, ax = plt.subplots(figsize=(7.0, 4.6))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    pool = box(ax, 32, 86, 36, 10, "140 resolved non-conforming cycles\n(test split)", fs=6.6)
    cards = box(ax, 32, 70, 36, 10, "12 case cards drawn\n(6 confirmed, 6 unconfirmed)", fs=6.6)
    arrow(ax, (50, 86), (50, 80), lw=1.1)

    pairs = box(ax, 32, 54, 36, 10,
                "6 matched pairs\n(matched on defect class,\nconfidence before/after)", fs=6.2)
    arrow(ax, (50, 70), (50, 64), lw=1.1)

    decks = []
    start_xs = [26, 50, 74]
    for i, name in enumerate(["Deck A", "Deck B", "Deck C"]):
        d = box(ax, 8 + i * 30, 38, 24, 9, f"{name}\n4 participants,\ncounterbalanced order", fs=5.9)
        decks.append(d)
        arrow(ax, (start_xs[i], 54), (d[0] + 12, 47.3), lw=1.0, rad=0.0)

    blind = box(ax, 15, 22, 70, 10,
                "Each participant rates all 12 cards BLIND\n(verifier status never disclosed) — C1–C5 Likert, C6 behavioural, C7 free text",
                ec=ORANGE, fc=ORNG_F, lw=1.2, fs=6.2, weight="bold")
    for d in decks:
        arrow(ax, (d[0] + 12, 38), (50, 32), lw=1.0, rad=0.0)

    scales = box(ax, 15, 8, 30, 10, "Post-task scales:\nE1–E8, T1–T8, A1–A5", fs=6.0)
    debrief = box(ax, 55, 8, 30, 10, "Debrief:\nverifier status disclosed", ec=GREEN, fc=GRN_F, fs=6.0)
    arrow(ax, (35, 22), (30, 18), lw=1.0)
    arrow(ax, (65, 22), (70, 18), lw=1.0)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    save(fig, "ch3", "fig_ch3_expert_study_design")


# ============================================================ 7. Unjustified counterfactual schematic
def fig_unjustified_counterfactual():
    rng = np.random.default_rng(7)
    fig, ax = plt.subplots(figsize=(6.4, 5.2))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    ax.set_aspect("equal")

    # Model's labelled-conforming region (large, pale)
    region = Ellipse((58, 52), 68, 58, facecolor=BLUE_F, edgecolor=BLUE,
                      linewidth=1.3, alpha=0.9, zorder=1)
    ax.add_patch(region)
    ax.text(78, 84, "model's labelled-\nconforming region\n$f(x)$ = conforming",
            fontsize=6.4, color=BLUE, ha="center", linespacing=1.25)

    # Real conforming data manifold (small dense cluster inside)
    cx, cy = 46, 46
    xs = cx + rng.normal(0, 5.5, 60)
    ys = cy + rng.normal(0, 5.5, 60)
    ax.scatter(xs, ys, s=9, color=GREEN, alpha=0.85, zorder=3,
               label="real conforming\nproduction cycles")
    manifold = Ellipse((cx, cy), 26, 24, facecolor=GRN_F, edgecolor=GREEN,
                        linewidth=1.1, alpha=0.5, zorder=2)
    ax.add_patch(manifold)
    ax.text(cx, cy + 17, "real conforming\ndata manifold", fontsize=6.2,
            color=GREEN, ha="center", linespacing=1.2)

    # Original non-conforming point and the search path
    x0 = (14, 20)
    ax.scatter(*x0, s=34, color=VERM, marker="X", zorder=5)
    ax.text(x0[0] - 2, x0[1] - 6, "$x$\nnon-conforming\ncycle", fontsize=6.2,
            color=VERM, ha="center", linespacing=1.2)

    xprime = (74, 60)
    ax.scatter(*xprime, s=40, color=VERM, marker="o", edgecolor="black",
               linewidth=0.8, zorder=5)
    ax.text(xprime[0] - 1, xprime[1] + 8, "$x'$ counterfactual\n(valid: $f(x')$=conforming)",
            fontsize=6.2, color=VERM, ha="right", linespacing=1.3)
    arrow(ax, x0, xprime, color=VERM, lw=1.3, style="-|>")

    # gap annotation, offset below the x-x' line so it doesn't cross the labels
    g1, g2 = (cx + 6, cy - 6), (xprime[0] - 2, xprime[1] - 14)
    arrow(ax, g1, g2, color="black", lw=0.9, style="<|-|>", z=6)
    ax.text((g1[0] + g2[0]) / 2, (g1[1] + g2[1]) / 2 - 5,
            "0.829 scaled units to\nnearest real conforming cycle",
            fontsize=6.0, ha="center", va="center", linespacing=1.3)

    ax.text(50, 4,
            "$x'$ is valid under $f$ but disconnected from where conforming production has actually occurred — "
            "an unjustified counterfactual (Laugel et al.)",
            ha="center", fontsize=6.4, style="italic", color="black", linespacing=1.3)

    fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.06)
    save(fig, "ch5", "fig_ch5_unjustified_counterfactual")


def main():
    fig_rq_map()
    fig_circularity_loop()
    fig_validation_levels()
    fig_tier_cascade()
    fig_shap_lime_division()
    fig_expert_study_design()
    fig_unjustified_counterfactual()


if __name__ == "__main__":
    main()
