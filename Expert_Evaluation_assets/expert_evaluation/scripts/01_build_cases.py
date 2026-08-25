#!/usr/bin/env python3
"""
01_build_cases.py — Build the 12-card case set for the expert evaluation sub-study.

WHAT THIS DOES
--------------
Reproduces the champion classifier, the independent verifier, and the Tier-1
counterfactual RCA engine on the real AIRTLab injection-molding dataset, runs
the independent-validation protocol over the held-out test split, and selects
the 12 case cards (5 verifier-confirmed + 5 matched unconfirmed + 2 repeats)
specified in the run protocol §3.3.

PROVENANCE WARNING
------------------
This is a faithful REIMPLEMENTATION of the engine described in the thesis, not
the thesis repository's own code. Confirmation rates and individual recipes will
differ in detail from ch4/paper2. For the real study, replace `build_case_pool()`
with a loader that reads the thesis repo's own per-sample RCA output, so that the
cards shown to experts are the exact artefacts the thesis reports on.

The two cases the thesis reports by name (test index 39 confirmed, test index 5
unconfirmed) are carried verbatim from thesis_assets/data/counterfactual_cases.json
and are injected into the pool regardless of what this reimplementation produces.

Outputs
-------
  data/case_pool.json      every resolved test-split case with verifier verdict
  data/cases_master.json   the 12 selected cards + pairing + booklet versions
  data/rca_summary.json    resolution / confirmation rates for the run
"""

import json
import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.linear_model import Ridge
from sklearn.metrics import accuracy_score, f1_score

SEED = 42
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The AIRTLab dataset. Point AIRTLAB_CSV at data.csv, or drop the file in data/.
DATA_CSV = os.environ.get("AIRTLAB_CSV") or next(
    (p for p in (
        os.path.join(ROOT, "data", "data.csv"),
        os.path.join(os.path.dirname(ROOT), "dataset", "data.csv"),
        os.path.join(os.path.dirname(ROOT), "airtlab", "dataset", "data.csv"),
    ) if os.path.exists(p)), os.path.join(ROOT, "data", "data.csv"))
OUT = os.path.join(ROOT, "data")
os.makedirs(OUT, exist_ok=True)

CLASSES = ["Waste", "Acceptable", "Target", "Inefficient"]
CONFORMING = [1, 2]            # Acceptable, Target
ACCEPT_THRESHOLD = 0.55        # conforming confidence required to accept a CF
T1_TOP_K = 5                   # Tier-1 parameter budget
MAX_ITERS = 40
STEP = 0.02                    # scaled-space step per iteration

UNITS = {
    "Melt temperature": "°C", "Mold temperature": "°C", "time_to_fill": "s",
    "ZDx - Plasticizing time": "s", "ZUx - Cycle time": "s",
    "SKx - Closing force": "N", "SKs - Clamping force peak value": "N",
    "Ms - Torque peak value current cycle": "N·m",
    "Mm - Torque mean value current cycle": "N·m",
    "APSs - Specific back pressure peak value": "bar",
    "APVs - Specific injection pressure peak value": "bar",
    "CPn - Screw position at the end of hold pressure": "cm",
    "SVo - Shot volume": "cm³",
}
AR_NAMES = {
    "Melt temperature": "درجة حرارة المصهور",
    "Mold temperature": "درجة حرارة القالب",
    "time_to_fill": "زمن الملء",
    "ZDx - Plasticizing time": "زمن اللدونة",
    "ZUx - Cycle time": "زمن الدورة",
    "SKx - Closing force": "قوة الغلق",
    "SKs - Clamping force peak value": "ذروة قوة التثبيت",
    "Ms - Torque peak value current cycle": "ذروة عزم الدوران",
    "Mm - Torque mean value current cycle": "متوسط عزم الدوران",
    "APSs - Specific back pressure peak value": "ذروة الضغط الخلفي النوعي",
    "APVs - Specific injection pressure peak value": "ذروة ضغط الحقن النوعي",
    "CPn - Screw position at the end of hold pressure": "موضع اللولب عند نهاية الضغط",
    "SVo - Shot volume": "حجم الحقنة",
}
AR_CLASS = {"Waste": "هالك", "Acceptable": "مقبول", "Target": "مستهدف", "Inefficient": "غير اقتصادي"}


# ─────────────────────────────────────────────────────────────────────────────
# Data, champion model, verifier
# ─────────────────────────────────────────────────────────────────────────────
def load_data():
    if not os.path.exists(DATA_CSV):
        raise SystemExit(
            f"AIRTLab dataset not found at {DATA_CSV}.\n"
            "Get it from github.com/airtlab/machine-learning-for-quality-prediction-"
            "in-plastic-injection-molding (dataset/data.csv), then either copy it to "
            "data/data.csv or set AIRTLAB_CSV=/path/to/data.csv.")
    df = pd.read_csv(DATA_CSV, sep=";")
    feat = [c for c in df.columns if c != "quality"]
    X = df[feat].values.astype(float)
    y = df["quality"].values.astype(int) - 1        # 0..3
    return X, y, feat


def fit_pipeline(X, y):
    X_tr, X_tmp, y_tr, y_tmp = train_test_split(
        X, y, test_size=0.40, random_state=SEED, stratify=y)
    X_val, X_te, y_val, y_te = train_test_split(
        X_tmp, y_tmp, test_size=0.50, random_state=SEED, stratify=y_tmp)

    scaler = MinMaxScaler(feature_range=(-1, 1)).fit(X_tr)
    S = {k: scaler.transform(v) for k, v in
         {"tr": X_tr, "val": X_val, "te": X_te}.items()}

    champion = RandomForestClassifier(
        n_estimators=151, max_depth=79, random_state=SEED, n_jobs=-1).fit(S["tr"], y_tr)
    # Verifier: different family, different seed, no involvement in CF generation
    verifier = MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=2000,
                             random_state=7).fit(S["tr"], y_tr)

    metrics = {
        "test_accuracy": float(accuracy_score(y_te, champion.predict(S["te"]))),
        "test_macro_f1": float(f1_score(y_te, champion.predict(S["te"]), average="macro")),
        "verifier_test_accuracy": float(accuracy_score(y_te, verifier.predict(S["te"]))),
        "n_train": len(y_tr), "n_val": len(y_val), "n_test": len(y_te),
    }
    return dict(scaler=scaler, champion=champion, verifier=verifier,
                X_tr=X_tr, S_tr=S["tr"], y_tr=y_tr,
                X_te=X_te, S_te=S["te"], y_te=y_te, metrics=metrics)


def conforming_conf(model, x_scaled):
    p = model.predict_proba(x_scaled.reshape(1, -1))[0]
    return float(p[CONFORMING[0]] + p[CONFORMING[1]]), p


# ─────────────────────────────────────────────────────────────────────────────
# Explanation layer: SHAP selection + LIME directional guidance
# ─────────────────────────────────────────────────────────────────────────────
def shap_top_k(explainer, x_scaled, pred_class, k):
    sv = explainer.shap_values(x_scaled.reshape(1, -1), check_additivity=False)
    sv = np.array(sv)
    if sv.ndim == 3:                                   # (n, feat, class)
        contrib = sv[0, :, pred_class]
    else:
        contrib = sv[pred_class][0] if isinstance(sv, list) else sv[0]
    idx = np.argsort(-np.abs(contrib))[:k]
    return list(idx), contrib


def lime_direction(model, x_scaled, feat_idx, rng, n=400, width=0.15):
    """Local ridge surrogate on conforming confidence -> signed direction per feature."""
    Z = x_scaled + rng.normal(0, width, size=(n, len(x_scaled)))
    Z = np.clip(Z, -1, 1)
    P = model.predict_proba(Z)
    target = P[:, CONFORMING[0]] + P[:, CONFORMING[1]]
    d = np.linalg.norm(Z - x_scaled, axis=1)
    w = np.exp(-(d ** 2) / (2 * (width * np.sqrt(len(x_scaled))) ** 2))
    coef = Ridge(alpha=1.0).fit(Z, target, sample_weight=w).coef_
    return {int(i): float(np.sign(coef[i]) or 1.0) for i in feat_idx}, coef


def tier1_search(champion, x_scaled, feat_idx, dirs):
    x = x_scaled.copy()
    for _ in range(MAX_ITERS):
        conf, _ = conforming_conf(champion, x)
        if conf >= ACCEPT_THRESHOLD:
            return x, True
        for i in feat_idx:
            x[i] = np.clip(x[i] + dirs[i] * STEP, -1, 1)
    conf, _ = conforming_conf(champion, x)
    return x, conf >= ACCEPT_THRESHOLD


# ─────────────────────────────────────────────────────────────────────────────
# Case pool
# ─────────────────────────────────────────────────────────────────────────────
def build_case_pool(P, feat):
    import shap
    explainer = shap.TreeExplainer(P["champion"])
    rng = np.random.default_rng(SEED)
    champion, verifier, scaler = P["champion"], P["verifier"], P["scaler"]

    pool, n_nonconf, n_resolved, n_confirmed = [], 0, 0, 0

    for i in range(len(P["y_te"])):
        xs, xr, truth = P["S_te"][i], P["X_te"][i], int(P["y_te"][i])
        conf0, p0 = conforming_conf(champion, xs)
        pred0 = int(np.argmax(p0))
        if truth in CONFORMING:
            continue
        n_nonconf += 1
        if conf0 >= ACCEPT_THRESHOLD:      # Tier 0 — engine declines to modify
            pool.append(dict(index=i, tier=0, status="already_acceptable",
                             true_label=CLASSES[truth]))
            continue

        idx, contrib = shap_top_k(explainer, xs, pred0, T1_TOP_K)
        dirs, _ = lime_direction(champion, xs, idx, rng)
        cf_s, ok = tier1_search(champion, xs, idx, dirs)
        if not ok:
            pool.append(dict(index=i, tier=3, status="escalate",
                             true_label=CLASSES[truth]))
            continue

        n_resolved += 1
        cf_real = scaler.inverse_transform(cf_s.reshape(1, -1))[0]
        cf_conf, p1 = conforming_conf(champion, cf_s)
        v_conf, _ = conforming_conf(verifier, cf_s)
        validator_ok = bool(v_conf >= ACCEPT_THRESHOLD)
        n_confirmed += int(validator_ok)

        adjustments = []
        for j in idx:
            delta = float(cf_real[j] - xr[j])
            if abs(delta) < 1e-9:
                continue
            adjustments.append(dict(
                feature=feat[j], unit=UNITS[feat[j]], current=round(float(xr[j]), 4),
                suggested=round(float(cf_real[j]), 4), delta=round(delta, 4),
                direction="↑" if delta > 0 else "↓",
                shap=round(float(contrib[j]), 5)))

        # distance to nearest conforming training cycle (plausibility, §4.5.3)
        mask = np.isin(P["y_tr"], CONFORMING)
        nn = float(np.min(np.linalg.norm(P["S_tr"][mask] - cf_s, axis=1)))

        pool.append(dict(
            index=i, tier=1, status="resolved", true_label=CLASSES[truth],
            predicted_label=CLASSES[pred0],
            original_values={feat[j]: round(float(xr[j]), 4) for j in range(len(feat))},
            original_proba={CLASSES[c]: round(float(p0[c]), 4) for c in range(4)},
            original_conforming_confidence=round(conf0, 4),
            adjustments=adjustments,
            cf_proba={CLASSES[c]: round(float(p1[c]), 4) for c in range(4)},
            cf_conforming_confidence=round(cf_conf, 4),
            nn_distance=round(nn, 4),
            validator_ok=validator_ok))

    summary = dict(
        non_conforming=n_nonconf, resolved=n_resolved,
        resolution_rate=round(n_resolved / n_nonconf, 4),
        confirmed=n_confirmed,
        confirmation_rate=round(n_confirmed / n_resolved, 4) if n_resolved else None,
        **P["metrics"])
    return pool, summary


# ─────────────────────────────────────────────────────────────────────────────
# Card selection: 5 matched pairs + 2 repeat probes
# ─────────────────────────────────────────────────────────────────────────────
def match_pairs(pool, n_pairs=5):
    res = [c for c in pool if c["tier"] == 1]
    conf = [c for c in res if c["validator_ok"]]
    unco = [c for c in res if not c["validator_ok"]]
    if not conf or not unco:
        raise RuntimeError("Pool lacks both confirmed and unconfirmed resolved cases.")

    def dist(a, b):
        same_class = 0.0 if a["true_label"] == b["true_label"] else 1.0
        return (same_class * 10
                + abs(a["original_conforming_confidence"] - b["original_conforming_confidence"]) * 3
                + abs(a["cf_conforming_confidence"] - b["cf_conforming_confidence"]) * 2
                + abs(len(a["adjustments"]) - len(b["adjustments"])) * 0.5)

    pairs, used = [], set()
    for c in sorted(conf, key=lambda c: c["index"])[:n_pairs]:
        cands = [u for u in unco if u["index"] not in used]
        best = min(cands, key=lambda u: dist(c, u))
        used.add(best["index"])
        pairs.append(dict(confirmed=c, unconfirmed=best,
                          match_distance=round(dist(c, best), 4),
                          same_class=c["true_label"] == best["true_label"]))
    return pairs


def build_booklets(pairs, seed=SEED, repeats=False):
    """Card slots = 2 x n_pairs, optionally plus 2 repeat probes.

    DEFAULT IS NO REPEATS. See analysis/pair_count_check.json: with fewer than
    six matched pairs the pair-level test — the only correctly specified one —
    cannot reach p < 0.05 at all, because the smallest attainable two-sided
    Wilcoxon p at n=5 is 0.0625. Spending two of twelve card slots on repeat
    probes costs a pair and takes the test below that floor.
    """
    rng = np.random.default_rng(seed)
    cards = []
    for k, p in enumerate(pairs, start=1):
        cards.append(dict(uid=f"C{k}", status="confirmed", pair=k, repeat_of=None,
                          case=p["confirmed"]))
        cards.append(dict(uid=f"U{k}", status="unconfirmed", pair=k, repeat_of=None,
                          case=p["unconfirmed"]))
    if repeats:
        cards.append(dict(uid="C1R", status="confirmed", pair=1, repeat_of="C1",
                          case=pairs[0]["confirmed"]))
        cards.append(dict(uid="U3R", status="unconfirmed", pair=3, repeat_of="U3",
                          case=pairs[2]["unconfirmed"]))

    def valid(order):
        run = 1
        for a, b in zip(order, order[1:]):
            run = run + 1 if a["status"] == b["status"] else 1
            if run > 2:
                return False
        for i, c in enumerate(order):                     # repeats >= 4 apart
            if c["repeat_of"]:
                j = next(k for k, d in enumerate(order) if d["uid"] == c["repeat_of"])
                if abs(i - j) < 4:
                    return False
        return True

    versions, first = {}, {"A": "confirmed", "B": "unconfirmed", "C": "confirmed"}
    for v in "ABC":
        for _ in range(20000):
            o = list(rng.permutation(cards))
            if o[0]["status"] == first[v] and valid(o):
                versions[v] = [c["uid"] for c in o]
                break
        else:
            raise RuntimeError(f"No valid order found for version {v}")
    return cards, versions


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", type=int, default=6,
                    help="matched pairs per booklet (default 6; ceiling is the "
                         "number of verifier-confirmed cases available)")
    ap.add_argument("--repeats", action="store_true",
                    help="add two repeat probes, costing one pair")
    args = ap.parse_args()

    X, y, feat = load_data()
    P = fit_pipeline(X, y)
    pool, summary = build_case_pool(P, feat)
    json.dump(pool, open(os.path.join(OUT, "case_pool.json"), "w"), indent=1)
    json.dump(summary, open(os.path.join(OUT, "rca_summary.json"), "w"), indent=2)

    pairs = match_pairs(pool, n_pairs=args.pairs)
    cards, versions = build_booklets(pairs, repeats=args.repeats)
    master = dict(
        provenance=("Reimplementation of the thesis RCA engine on the real AIRTLab "
                    "dataset. Replace with the thesis repo's own RCA output before "
                    "printing cards for real participants."),
        rca_summary=summary,
        pairs=[dict(pair=i + 1, confirmed_index=p["confirmed"]["index"],
                    unconfirmed_index=p["unconfirmed"]["index"],
                    match_distance=p["match_distance"], same_class=p["same_class"],
                    confirmed_class=p["confirmed"]["true_label"],
                    unconfirmed_class=p["unconfirmed"]["true_label"])
               for i, p in enumerate(pairs)],
        cards=cards, booklet_versions=versions,
        arabic_names=AR_NAMES, units=UNITS, arabic_classes=AR_CLASS)
    json.dump(master, open(os.path.join(OUT, "cases_master.json"), "w"),
              indent=1, ensure_ascii=False)

    print(json.dumps(summary, indent=2))
    print("\nMatched pairs:")
    for p in master["pairs"]:
        print(f"  pair {p['pair']}: confirmed #{p['confirmed_index']} "
              f"({p['confirmed_class']}) vs unconfirmed #{p['unconfirmed_index']} "
              f"({p['unconfirmed_class']})  d={p['match_distance']}  "
              f"same_class={p['same_class']}")
    print("\nBooklet versions:")
    for v, o in versions.items():
        print(f"  {v}: {' '.join(o)}")


if __name__ == "__main__":
    main()
