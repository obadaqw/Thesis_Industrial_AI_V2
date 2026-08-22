"""
generate_architecture_figure.py — Figure 3.1: system architecture.

Produces thesis_assets/figures/ch3/fig_ch3_system_architecture.{png,pdf}

Unlike the result figures in generate_thesis_figures.py, this figure carries no
measured values: it is a structural diagram of the deployed application, drawn
so that its style (serif, 300 DPI, white ground, black text, Okabe-Ito accents)
matches the rest of the thesis plates.

Panel (a) is the layered application: eight Streamlit pages over fourteen
src/ modules over the persistence layer, with two optional external services.
Panel (b) is the RCA critical path described in Chapter 3 — the path on which
the thesis contribution depends — with the independent verifier shown
downstream of, and disconnected from, the counterfactual search that produced
the candidate it judges.

Usage:
    python scripts/generate_architecture_figure.py
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_CH3 = os.path.join(BASE, "thesis_assets", "figures", "ch3")

# ── House style (mirrors generate_thesis_figures.py) ─────────────────────────
BLUE   = "#0072B2"   # RCA / XAI path
BLUE_F = "#DCEBF5"
ORANGE = "#D55E00"   # independent verifier
ORNG_F = "#FAE3D6"
GREEN  = "#009E73"   # persistence
GRN_F  = "#DDF0EA"
GREY   = "#666666"
BAND   = "#F4F4F4"

plt.rcParams.update({
    "font.family": "serif",
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "figure.facecolor": "white",
    "text.color": "black",
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
})


def band(ax, x, y, w, h, label, sublabel=None):
    """Layer band: light background rectangle with a rotated left-edge label."""
    ax.add_patch(Rectangle((x, y), w, h, facecolor=BAND, edgecolor="#BBBBBB",
                           linewidth=0.7, zorder=1))
    txt = label if sublabel is None else f"{label}\n{sublabel}"
    ax.text(x + 1.6, y + h / 2, txt, rotation=90, ha="center", va="center",
            fontsize=7.2, color=GREY, zorder=3, linespacing=1.3)


def box(ax, x, y, w, h, text, ec="black", fc="white", lw=0.8, fs=6.4,
        ls="solid", weight="normal", tc="black", z=4):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle="round,pad=0,rounding_size=1.1",
                                facecolor=fc, edgecolor=ec, linewidth=lw,
                                linestyle=ls, zorder=z))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color=tc, fontweight=weight, zorder=z + 1,
            linespacing=1.25)
    return (x, y, w, h)


def arrow(ax, p1, p2, color="black", lw=0.9, ls="solid", style="-|>",
          rad=0.0, z=6):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=8,
                                 color=color, linewidth=lw, linestyle=ls,
                                 shrinkA=0, shrinkB=0, zorder=z,
                                 connectionstyle=f"arc3,rad={rad}"))


def panel_a(ax):
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    ax.text(0, 99, "(a)  Layered application", fontsize=8.5, fontweight="bold",
            va="top", ha="left")

    LX, LW = 0, 74          # layer band x, width
    IX, IW = LX + 4.5, 67   # inner tile area

    # ── Presentation layer: 8 Streamlit pages ────────────────────────────────
    band(ax, LX, 70, LW, 25, "Presentation", "Streamlit, 8 pages")
    pages = [
        ("Model Forge", "E"), ("XAI Lab", "E"),
        ("RCA Investigator", "E \u00b7 Q"), ("Digital Twin", "O"),
        ("Smart Reports", "O \u00b7 Q"), ("ISO 9001 Dashboard", "Q"),
        ("Drift Monitor", "E \u00b7 Q"), ("Cycle History", "O \u00b7 E \u00b7 Q"),
    ]
    tw, th, gx, gy = 15.6, 9.5, 1.5, 2.0
    for i, (name, role) in enumerate(pages):
        c, r = i % 4, i // 4
        x = IX + c * (tw + gx)
        y = 82.5 - r * (th + gy)
        hi = name in ("XAI Lab", "RCA Investigator")
        box(ax, x, y, tw, th, f"{name}\n[{role}]",
            ec=BLUE if hi else "black", fc=BLUE_F if hi else "white",
            lw=1.0 if hi else 0.8)

    # ── Core layer: 14 src/ modules ──────────────────────────────────────────
    band(ax, LX, 27, LW, 38, "Core library", "src/, 14 modules")
    mods = [
        ("data_pipeline", 0), ("model_factory", 0),
        ("xai_engine", 1), ("counterfactual_rca", 1),
        ("rca_surrogate", 0), ("digital_twin", 0),
        ("drift_detector", 0), ("iso9001_metrics", 0),
        ("llm_wrapper", 0), ("telegram_notifier", 0),
        ("cycle_store", 0), ("experiment_tracker", 0),
        ("role_manager", 0), ("config", 0),
    ]
    subs = {
        "data_pipeline": "MinMaxScaler [-1,1]\nstratified split",
        "model_factory": "6-algorithm zoo\n5-fold CV",
        "xai_engine": "SHAP TreeExplainer\nLIME tabular",
        "counterfactual_rca": "3-tier CF search\n+ MLP verifier",
        "rca_surrogate": "z-score component\nhealth monitor",
        "digital_twin": "OEE simulation\nA \u00d7 P \u00d7 Q",
        "drift_detector": "PSI +\nPage-Hinkley",
        "iso9001_metrics": "Cp / Cpk\ncapability",
        "llm_wrapper": "Groq shift\nreports",
        "telegram_notifier": "async push\nalerts",
        "cycle_store": "SQLite audit\nwrite / read",
        "experiment_tracker": "JSON run\nhistory",
        "role_manager": "3-role\nview gate",
        "config": "secret\nresolution",
    }
    tw, th, gx, gy = 15.6, 7.6, 1.5, 1.5
    for i, (m, hi) in enumerate(mods):
        c, r = i % 4, i // 4
        x = IX + c * (tw + gx)
        y = 54.6 - r * (th + gy)
        box(ax, x, y, tw, th, f"{m}.py\n{subs[m]}",
            ec=BLUE if hi else "black", fc=BLUE_F if hi else "white",
            lw=1.1 if hi else 0.8, fs=5.5,
            weight="bold" if hi else "normal")

    # ── Persistence layer ────────────────────────────────────────────────────
    band(ax, LX, 6, LW, 17, "Persistence", "on disk")
    stores = [
        "models/checkpoints/\nRF champion, MLP\nverifier, scaler (.pkl)",
        "data/processed/\ntrain / val / test\nsplits (.csv)",
        "models/*.json\nexperiment and\nresult records",
        "cycles.db\nSQLite cycle\naudit trail",
    ]
    tw, th, gx = 15.6, 12.5, 1.5
    for i, s in enumerate(stores):
        box(ax, IX + i * (tw + gx), 8.5, tw, th, s,
            ec=GREEN, fc=GRN_F, lw=0.9, fs=5.4)

    ax.text(IX, 2.5, "Roles:  O = Operator  \u00b7  E = AI Engineer  \u00b7  "
                     "Q = Quality Manager   (soft interface gate, "
                     "role_manager.py \u2014 not access control)",
            fontsize=5.9, color=GREY, va="center", ha="left")

    # ── External services ────────────────────────────────────────────────────
    ax.add_patch(Rectangle((78, 27), 22, 38, facecolor="white",
                           edgecolor="#BBBBBB", linewidth=0.7,
                           linestyle=(0, (4, 3)), zorder=1))
    ax.text(89, 62.5, "External services", fontsize=7.2, color=GREY,
            ha="center", va="center")
    box(ax, 80, 49, 18, 10.5,
        "Groq API\nLlama-3.3-70B\nshift-report text",
        ec=GREY, fc="white", lw=0.8, ls=(0, (3, 2)), fs=5.6)
    box(ax, 80, 35, 18, 10.5,
        "Telegram Bot API\noperator push\nnotification",
        ec=GREY, fc="white", lw=0.8, ls=(0, (3, 2)), fs=5.6)
    ax.text(89, 30.5, "optional \u2014 the system\ndegrades gracefully\n"
                      "without either",
            fontsize=5.4, color=GREY, ha="center", va="center",
            linespacing=1.4)

    # Vertical flow arrows between layers
    for x in (18, 37, 56):
        arrow(ax, (x, 70.0), (x, 65.2), color=GREY, lw=0.8)
        arrow(ax, (x, 65.2), (x, 70.0), color=GREY, lw=0.8)
        arrow(ax, (x, 27.0), (x, 23.2), color=GREY, lw=0.8)
        arrow(ax, (x, 23.2), (x, 27.0), color=GREY, lw=0.8)
    # Core -> external
    arrow(ax, (74.2, 54), (79.8, 54.2), color=GREY, lw=0.8, ls=(0, (3, 2)))
    arrow(ax, (74.2, 40), (79.8, 40.2), color=GREY, lw=0.8, ls=(0, (3, 2)))


def panel_b(ax):
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    ax.text(0, 99, "(b)  Root-cause analysis critical path",
            fontsize=8.5, fontweight="bold", va="top", ha="left")
    ax.text(0, 93.0, "One production cycle, end to end. All search is performed "
                     "in scaled [-1, 1] space; physical bounds are clipped at "
                     "every iteration.",
            fontsize=6.0, color=GREY, va="top", ha="left")

    R1, R2, R3, R4 = 76, 53, 22, 0
    H = 11.5

    # ── Row 1: ingest -> prediction ──────────────────────────────────────────
    a = box(ax, 0, R1, 18, H, "Cycle\n13 process parameters\nphysical units",
            fs=5.9)
    b = box(ax, 22, R1, 16, H, "data_pipeline\nMinMaxScaler\n[-1, 1]", fs=5.9)
    c = box(ax, 42, R1, 18, H,
            "Champion RF\nn=151, depth 79\nP(class) over 4 classes",
            fs=5.9, weight="bold")
    d = box(ax, 64, R1, 15, H, "P(Acc) + P(Tgt)\n\u2265 0.55 ?", fs=6.0)
    e = box(ax, 83, R1, 17, H, "Tier 0\nalready acceptable\nno action", fs=5.9)
    for p_, q_ in ((a, b), (b, c), (c, d), (d, e)):
        arrow(ax, (p_[0] + p_[2], R1 + H / 2), (q_[0], R1 + H / 2))
    ax.text(81.0, R1 + H / 2 + 2.6, "yes", fontsize=5.6, color=GREY,
            ha="center")

    # wrap into row 2
    arrow(ax, (71.5, R1), (71.5, 68.5), color=BLUE, lw=1.1, style="-")
    arrow(ax, (71.5, 68.5), (60.5, 68.5), color=BLUE, lw=1.1, style="-")
    arrow(ax, (60.5, 68.5), (60.5, R2 + H), color=BLUE, lw=1.1)
    ax.text(73.2, 70.5, "no \u2014 non-conforming cycle", fontsize=5.8,
            color=BLUE, ha="left", va="center")

    # ── Row 2: XAI + tier cascade (right to left) ────────────────────────────
    f = box(ax, 51.5, R2, 18, H,
            "xai_engine\nSHAP selects top-5\nLIME gives direction",
            ec=BLUE, fc=BLUE_F, lw=1.1, fs=5.9, weight="bold")
    g = box(ax, 30, R2, 18, H,
            "Tier 1\nSHAP-selected,\nLIME-directed search", ec=BLUE,
            fc=BLUE_F, lw=1.0, fs=5.9)
    h = box(ax, 8, R2, 18, H,
            "Tier 2\ncentroid of 15 nearest\ngood samples, top-7", ec=BLUE,
            fc=BLUE_F, lw=1.0, fs=5.9)
    arrow(ax, (f[0], R2 + H / 2), (g[0] + g[2], R2 + H / 2), color=BLUE, lw=1.1)
    arrow(ax, (g[0], R2 + H / 2), (h[0] + h[2], R2 + H / 2), color=BLUE, lw=1.1)
    ax.text(29.0, R2 + H / 2 + 2.4, "fail", fontsize=5.5, color=GREY,
            ha="center")

    # Tier 3 escalation, branching from Tier 2
    box(ax, 30, 38, 18, 9.5,
        "Tier 3\nescalate to engineer\nno adjustment issued",
        ec=GREY, fc="white", lw=0.9, ls=(0, (3, 2)), fs=5.9)
    arrow(ax, (21, R2), (21, 42.75), color=GREY, lw=0.9, ls=(0, (3, 2)),
          style="-")
    arrow(ax, (21, 42.75), (30, 42.75), color=GREY, lw=0.9, ls=(0, (3, 2)))
    ax.text(22.2, 45.2, "fail", fontsize=5.5, color=GREY, ha="left")

    # accepted counterfactual descends into row 3
    arrow(ax, (13, R2), (13, R3 + H), color=BLUE, lw=1.1)
    ax.text(11.4, 45.5, "accepted\ncounterfactual\nP(Acc)+P(Tgt) \u2265 0.55",
            fontsize=5.6, color=BLUE, ha="right", va="center",
            linespacing=1.35)

    # ── Row 3: the circularity boundary ──────────────────────────────────────
    ax.add_patch(Rectangle((1.5, 19.5), 51.0, 16.5, facecolor="none",
                           edgecolor=ORANGE, linewidth=0.9,
                           linestyle=(0, (4, 3)), zorder=2))
    j = box(ax, 4, R3, 21, H,
            "Independent verifier\nMLPClassifier, seed 7\n"
            "fitted on X_train only",
            ec=ORANGE, fc=ORNG_F, lw=1.2, fs=5.9, weight="bold")
    k = box(ax, 31, R3, 19, H,
            "validator_ok\ncarried with every\nrecommendation", ec=ORANGE,
            fc=ORNG_F, lw=1.0, fs=5.9)
    arrow(ax, (j[0] + j[2], R3 + H / 2), (k[0], R3 + H / 2), color=ORANGE,
          lw=1.1)
    ax.text(27.0, 17.0,
            "Circularity boundary \u2014 the verifier is called only after "
            "search terminates (\u00a73.4, \u00a74.3)",
            fontsize=5.8, color=ORANGE, ha="center", va="center")

    l = box(ax, 57, R3, 21, H,
            "Inverse transform\nadjustments returned\nin physical units",
            fs=5.9)
    arrow(ax, (50, R3 + H / 2), (57, R3 + H / 2), color=ORANGE, lw=1.1)

    # ── Row 4: outputs ───────────────────────────────────────────────────────
    outs = [
        ("Operator interface\nRCA Investigator page\nadjustment + verdict",
         "black", "white"),
        ("cycle_store\nSQLite audit trail\ntraceability record", GREEN, GRN_F),
        ("llm_wrapper\nGroq shift report\nnarrative summary", GREY, "white"),
        ("telegram_notifier\npush alert to\nthe floor", GREY, "white"),
    ]
    tw, gx = 22.5, 3.3
    xs = []
    for n, (t, ec, fc) in enumerate(outs):
        x = n * (tw + gx)
        xs.append(x + tw / 2)
        box(ax, x, R4, tw, 11.0, t, ec=ec, fc=fc, lw=0.9, fs=5.7,
            ls=(0, (3, 2)) if ec == GREY else "solid")
    arrow(ax, (67.5, R3), (67.5, 14.0), color="black", lw=1.0, style="-")
    arrow(ax, (xs[0], 14.0), (xs[-1], 14.0), color="black", lw=1.0, style="-")
    for x in xs:
        arrow(ax, (x, 14.0), (x, R4 + 11.2), color="black", lw=1.0)


def main():
    os.makedirs(FIG_CH3, exist_ok=True)
    fig, (ax_a, ax_b) = plt.subplots(
        2, 1, figsize=(7.0, 9.4),
        gridspec_kw={"height_ratios": [1.06, 1.0], "hspace": 0.10})
    fig.patch.set_facecolor("white")
    panel_a(ax_a)
    panel_b(ax_b)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    for ext in ("png", "pdf"):
        p = os.path.join(FIG_CH3, f"fig_ch3_system_architecture.{ext}")
        fig.savefig(p, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  saved {p}")
    plt.close(fig)


if __name__ == "__main__":
    main()
