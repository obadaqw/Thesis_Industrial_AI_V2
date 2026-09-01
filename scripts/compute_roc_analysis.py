"""
compute_roc_analysis.py — Binary non-conformance ROC analysis for the
champion Random Forest classifier and the independent MLP verifier.

Does not retrain the champion (loaded from models/checkpoints/current_model.pkl)
and does not re-run the counterfactual search. The MLP verifier has no
persisted checkpoint anywhere in this repository -- src/counterfactual_rca.py
and src/greedy_rca.py both construct it fresh, in memory, on every run, with
a fixed architecture and random_state=7 (see docs/hyperparameter_provenance.md
and ch3.tex Sec. "The Independent MLP Verifier"). This script reproduces it
via the identical call. That reproduction is bit-for-bit deterministic --
verified by training it twice in separate processes and comparing
coefs_[0].sum() and train accuracy exactly -- so this is not a retrain that
can produce different numbers; it is the only way this codebase ever obtains
that model.

Binary collapse: non-conforming = {Waste, Inefficient} (positive),
conforming = {Acceptable, Target} (negative). Score s = P(Waste) + P(Inefficient).

Hard abort conditions (A, B, C) recompute the reference numbers this
analysis must not contradict. On any mismatch this script prints the
mismatch and exits nonzero without writing roc_analysis.json.

Usage:
    python scripts/compute_roc_analysis.py
"""

import os
import sys
import json
import hashlib
import io
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import joblib
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    roc_curve, roc_auc_score, average_precision_score,
    precision_score, recall_score,
)

SCRIPT_VERSION = "compute_roc_analysis.py v1.0"

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
CKPT = os.path.join(BASE, "models", "checkpoints")
DATA_DIR = os.path.join(BASE, "thesis_assets", "data")
OUT = os.path.join(DATA_DIR, "roc_analysis.json")

CLASS_NAMES = ["Waste", "Acceptable", "Target", "Inefficient"]
NON_CONFORMING = [0, 3]   # Waste, Inefficient -> positive
CONFORMING = [1, 2]       # Acceptable, Target -> negative

SPLIT_SEED = 42
VERIFIER_SEED = 7
CONFIDENCE_THRESHOLD = 0.55   # champion acceptance threshold; NOT applied to
                              # the verifier -- see roc_analysis.json's
                              # verifier.theta_note.

# Reference figures this analysis must reproduce (abort otherwise).
EXPECTED_ACCURACY = 0.9381
EXPECTED_CLASS_COUNTS = {"Waste": 74, "Acceptable": 82, "Target": 62, "Inefficient": 73}
EXPECTED_NC_RECALL = 0.9456
EXPECTED_NC_PRECISION = 0.9329

N_BOOTSTRAP = 2000
BOOTSTRAP_SEED = 42
THRESHOLDS = [round(0.30 + 0.05 * i, 2) for i in range(9)]  # 0.30 .. 0.70
THETA_GRID = [0.55, 0.65, 0.75, 0.85, 0.95]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_estimator(estimator) -> str:
    buf = io.BytesIO()
    joblib.dump(estimator, buf)
    return hashlib.sha256(buf.getvalue()).hexdigest()


def load_split(name: str):
    X = pd.read_csv(os.path.join(PROC, f"X_{name}.csv"))
    y_raw = pd.read_csv(os.path.join(PROC, f"y_{name}.csv")).values.ravel()
    y = y_raw - 1 if y_raw.min() > 0 else y_raw
    return X, y


def bootstrap_auc_ci(y_bin: np.ndarray, s: np.ndarray, n_boot: int, seed: int):
    rng = np.random.RandomState(seed)
    n = len(y_bin)
    aucs = []
    skipped = 0
    for _ in range(n_boot):
        idx = rng.randint(0, n, size=n)
        yb, sb = y_bin[idx], s[idx]
        if len(np.unique(yb)) < 2:
            skipped += 1
            continue
        aucs.append(roc_auc_score(yb, sb))
    lo, hi = np.percentile(aucs, [2.5, 97.5])
    return float(lo), float(hi), skipped, len(aucs)


def deployed_operating_point(y_bin: np.ndarray, pred_argmax: np.ndarray,
                              fpr_curve: np.ndarray, tpr_curve: np.ndarray):
    nc_pred = np.isin(pred_argmax, NON_CONFORMING).astype(int)
    tp = int(np.sum((y_bin == 1) & (nc_pred == 1)))
    fn = int(np.sum((y_bin == 1) & (nc_pred == 0)))
    fp = int(np.sum((y_bin == 0) & (nc_pred == 1)))
    tn = int(np.sum((y_bin == 0) & (nc_pred == 0)))

    tpr = tp / (tp + fn)
    fpr = fp / (fp + tn)
    precision = tp / (tp + fp) if (tp + fp) else float("nan")
    recall = tpr

    # fpr_curve is monotonically non-decreasing (sklearn roc_curve guarantee).
    curve_tpr_at_fpr = float(np.interp(fpr, fpr_curve, tpr_curve))
    delta = tpr - curve_tpr_at_fpr
    if abs(delta) < 1e-9:
        position = "on"
    elif delta > 0:
        position = "above"
    else:
        position = "below"

    return {
        "rule": "argmax over four classes",
        "tpr": round(tpr, 4), "fpr": round(fpr, 4),
        "precision": round(precision, 4), "recall": round(recall, 4),
        "escapes": fn, "false_alarms": fp,
        "curve_tpr_at_same_fpr": round(curve_tpr_at_fpr, 4),
        "position_relative_to_curve": position,
    }, precision, recall


def threshold_table(y_bin: np.ndarray, s: np.ndarray, thresholds):
    n_pos = int(y_bin.sum())
    n_neg = int((1 - y_bin).sum())
    rows = []
    for t in thresholds:
        pred_pos = (s >= t).astype(int)
        tp = int(np.sum((y_bin == 1) & (pred_pos == 1)))
        fn = int(np.sum((y_bin == 1) & (pred_pos == 0)))
        fp = int(np.sum((y_bin == 0) & (pred_pos == 1)))
        tn = int(np.sum((y_bin == 0) & (pred_pos == 0)))
        rows.append({
            "threshold": t,
            "tpr": round(tp / n_pos, 4),
            "fpr": round(fp / n_neg, 4),
            "escapes": fn,
            "false_alarms": fp,
        })
    # Local exchange rate between adjacent rows (ascending threshold):
    # lowering the threshold from row i to row i-1 prevents
    # (escapes[i] - escapes[i-1]) escapes at the cost of
    # (false_alarms[i-1] - false_alarms[i]) additional false alarms.
    rows[0]["false_alarms_per_escape_prevented"] = None
    for i in range(1, len(rows)):
        d_escapes_prevented = rows[i]["escapes"] - rows[i - 1]["escapes"]
        d_false_alarms = rows[i - 1]["false_alarms"] - rows[i]["false_alarms"]
        if d_escapes_prevented > 0:
            rows[i]["false_alarms_per_escape_prevented"] = round(
                d_false_alarms / d_escapes_prevented, 4)
        else:
            rows[i]["false_alarms_per_escape_prevented"] = None
    return rows


def roc_points_from_curve(fpr, tpr, thr):
    return [{"fpr": round(float(f), 6), "tpr": round(float(t), 6),
              "threshold": (None if not np.isfinite(th) else round(float(th), 6))}
             for f, t, th in zip(fpr, tpr, thr)]


def analyse_binary_model(name: str, y_bin: np.ndarray, proba: np.ndarray,
                          pred_argmax: np.ndarray, expected_precision=None,
                          expected_recall=None):
    s = proba[:, 0] + proba[:, 3]
    fpr, tpr, thr = roc_curve(y_bin, s)
    auc = roc_auc_score(y_bin, s)
    ap = average_precision_score(y_bin, s)
    ci_lo, ci_hi, skipped, used = bootstrap_auc_ci(y_bin, s, N_BOOTSTRAP, BOOTSTRAP_SEED)

    dep_point, dep_precision, dep_recall = deployed_operating_point(
        y_bin, pred_argmax, fpr, tpr)

    if expected_recall is not None and round(dep_recall, 4) != expected_recall:
        return None, ("Abort condition C failed for %s: recall %.4f != expected %.4f"
                       % (name, dep_recall, expected_recall))
    if expected_precision is not None and round(dep_precision, 4) != expected_precision:
        return None, ("Abort condition C failed for %s: precision %.4f != expected %.4f"
                       % (name, dep_precision, expected_precision))

    result = {
        "n_test": int(len(y_bin)),
        "n_positive": int(y_bin.sum()),
        "n_negative": int((1 - y_bin).sum()),
        "score_definition": "P(Waste) + P(Inefficient)",
        "roc_auc": round(float(auc), 4),
        "roc_auc_ci95": [round(ci_lo, 4), round(ci_hi, 4)],
        "roc_auc_ci95_bootstrap_n": used,
        "roc_auc_ci95_bootstrap_skipped_degenerate": skipped,
        "average_precision": round(float(ap), 4),
        "deployed_operating_point": dep_point,
        "roc_points": roc_points_from_curve(fpr, tpr, thr),
        "threshold_table": threshold_table(y_bin, s, THRESHOLDS),
    }
    return result, None


def main():
    print("=" * 60)
    print("  ROC/AUC ANALYSIS -- binary non-conformance collapse")
    print("=" * 60)

    # ---- Classifier ---------------------------------------------------
    model_path = os.path.join(CKPT, "current_model.pkl")
    model = joblib.load(model_path)
    X_test, y_test = load_split("test")

    pred = model.predict(X_test)
    acc = float(np.mean(pred == y_test))
    print(f"\nClassifier: {type(model).__name__}")
    print(f"  Recomputed test accuracy: {acc:.4f} (expected {EXPECTED_ACCURACY})")
    if round(acc, 4) != EXPECTED_ACCURACY:
        print("ABORT (condition A): argmax accuracy does not match "
              "tbl_ch4_test_performance.csv. Writing nothing.")
        sys.exit(1)

    counts = {CLASS_NAMES[i]: int(np.sum(y_test == i)) for i in range(4)}
    print(f"  Class counts: {counts} (expected {EXPECTED_CLASS_COUNTS})")
    if counts != EXPECTED_CLASS_COUNTS:
        print("ABORT (condition B): test-split class counts do not match "
              "class_distribution.json. Writing nothing.")
        sys.exit(1)

    y_bin_clf = np.isin(y_test, NON_CONFORMING).astype(int)
    proba_clf = model.predict_proba(X_test)

    clf_result, err = analyse_binary_model(
        "classifier", y_bin_clf, proba_clf, pred,
        expected_precision=EXPECTED_NC_PRECISION,
        expected_recall=EXPECTED_NC_RECALL,
    )
    if clf_result is None:
        print(f"ABORT (condition C): {err}. Writing nothing.")
        sys.exit(1)
    clf_result["model"] = type(model).__name__
    print(f"  ROC-AUC: {clf_result['roc_auc']} "
          f"(95% CI {clf_result['roc_auc_ci95']}), AP: {clf_result['average_precision']}")
    print(f"  Deployed operating point: {clf_result['deployed_operating_point']}")

    # ---- Verifier -------------------------------------------------------
    print("\nVerifier: MLPClassifier (reconstructed, random_state=7 -- see "
          "module docstring; no persisted checkpoint exists for this model)")
    X_train, y_train = load_split("train")
    verifier = MLPClassifier(
        hidden_layer_sizes=(100, 50), max_iter=1000,
        random_state=VERIFIER_SEED, early_stopping=True, n_iter_no_change=20,
    )
    verifier.fit(X_train, y_train)
    train_acc = float(verifier.score(X_train, y_train))
    print(f"  Train accuracy (own reproduction): {train_acc:.4f}")

    pred_v = verifier.predict(X_test)
    test_acc_v = float(np.mean(pred_v == y_test))
    print(f"  Held-out test accuracy (4-class argmax): {test_acc_v:.4f}")

    y_bin_ver = np.isin(y_test, NON_CONFORMING).astype(int)
    proba_ver = verifier.predict_proba(X_test)

    ver_result, err = analyse_binary_model(
        "verifier", y_bin_ver, proba_ver, pred_v,
        expected_precision=None, expected_recall=None,
    )
    ver_result["model"] = "MLPClassifier"
    ver_result["test_accuracy_argmax"] = round(test_acc_v, 4)
    ver_result["train_accuracy_own_reproduction"] = round(train_acc, 4)

    # theta: Task 0 discovery finding -- CONFIDENCE_THRESHOLD=0.55 is applied
    # to the CHAMPION's P(Acceptable)+P(Target) during counterfactual search
    # termination (src/counterfactual_rca.py CONFIDENCE_THRESHOLD), never to
    # the verifier. The verifier's own confirmation rule is a hard argmax
    # (validator.predict(), confirmed in ch3.tex "The Independent MLP
    # Verifier": "validator_ok is true if and only if the verifier's own
    # predicted class falls in {Acceptable, Target}"). There is therefore no
    # probability threshold to sweep for the verifier's actual deployed
    # decision; theta_points is left empty and default_theta null so that
    # Task 2 omits theta markings on the verifier ROC panel per the brief's
    # own contingency, rather than fabricating an unused threshold.
    ver_result["theta_points"] = []
    ver_result["default_theta"] = None
    ver_result["theta_applicable"] = False
    ver_result["theta_note"] = (
        "CONFIDENCE_THRESHOLD=0.55 (src/counterfactual_rca.py) is applied to "
        "the champion classifier's P(Acceptable)+P(Target) to accept a "
        "counterfactual during search; it is never applied to the verifier. "
        "The verifier's confirmation rule (validator_ok) is the verifier's "
        "own argmax predicted class, not a thresholded probability -- see "
        "ch3.tex Sec. 'The Independent MLP Verifier'. The verifier's "
        "deployed_operating_point below (its own argmax rule) is the honest "
        "analogue of a 'default theta' marking."
    )
    print(f"  ROC-AUC: {ver_result['roc_auc']} "
          f"(95% CI {ver_result['roc_auc_ci95']}), AP: {ver_result['average_precision']}")
    print(f"  Deployed operating point (own argmax): {ver_result['deployed_operating_point']}")
    print("  theta_points: [] -- CONFIDENCE_THRESHOLD is not applied to the "
          "verifier (see theta_note in output).")

    # ---- Provenance -----------------------------------------------------
    provenance = {
        "classifier_sha256": sha256_file(model_path),
        "verifier_sha256": sha256_estimator(verifier),
        "verifier_note": "No persisted checkpoint exists; sha256 is of this "
                          "run's in-memory reconstruction (deterministic -- "
                          "see module docstring).",
        "split_seed": SPLIT_SEED,
        "verifier_training_seed": VERIFIER_SEED,
        "champion_confidence_threshold": CONFIDENCE_THRESHOLD,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "script": SCRIPT_VERSION,
    }

    out = {
        "classifier": clf_result,
        "verifier": ver_result,
        "provenance": provenance,
    }

    os.makedirs(DATA_DIR, exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=2)

    print(f"\nSaved to: {OUT}")
    print("=" * 60)


if __name__ == "__main__":
    main()
