"""
14_reconcile_verifier.py — re-derive verifier_status for the 12 expert-eval
cards using the THESIS REPOSITORY'S OWN independent MLP verifier, exactly as
trained by src/counterfactual_rca.py (MLPClassifier, hidden_layer_sizes=
(100,50), random_state=7, early_stopping=True, n_iter_no_change=20, fit on
X_train), rather than the study package's standalone reimplementation.

Why this is valid: test_index N in cases_master.json's "original_values"
matches data/processed/X_test.csv row N (inverse-scaled) to four decimal
places (checked by hand for index 7 before writing this script) -- the
reimplementation used the same seed=42 stratified split on the same AIRTLab
data, so the two test splits are row-identical. The adjusted (suggested)
parameter values on each card are therefore valid inputs to re-score with
the real verifier: nothing about the recommendation changes, only which
verifier is asked to judge it.

Usage (run from repo root, needs the main thesis venv with sklearn/joblib):
    .venv/Scripts/python.exe Expert_Evaluation_assets/expert_evaluation/scripts/14_reconcile_verifier.py
"""
import json
import os

import joblib
import numpy as np
import pandas as pd
from sklearn.neural_network import MLPClassifier

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
MODELS_DIR = os.path.join(BASE, "models", "checkpoints")
PROCESSED_DIR = os.path.join(BASE, "data", "processed")
EVAL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TARGET_CLASSES = {1, 2}  # 0-based: 1=Acceptable, 2=Target


def main():
    scaler = joblib.load(os.path.join(MODELS_DIR, "scaler.pkl"))
    feature_names = joblib.load(os.path.join(MODELS_DIR, "feature_names.pkl"))

    X_train_df = pd.read_csv(os.path.join(PROCESSED_DIR, "X_train.csv"))
    y_train_raw = pd.read_csv(os.path.join(PROCESSED_DIR, "y_train.csv")).values.ravel()
    y_train = y_train_raw - 1 if y_train_raw.min() > 0 else y_train_raw
    X_train = X_train_df.values

    print("Training the thesis's own independent MLP verifier (seed=7), exactly "
          "as src/counterfactual_rca.py does...")
    validator = MLPClassifier(
        hidden_layer_sizes=(100, 50), max_iter=1000,
        random_state=7, early_stopping=True, n_iter_no_change=20,
    )
    validator.fit(X_train, y_train)
    train_acc = validator.score(X_train, y_train)
    print(f"  Verifier train accuracy: {train_acc:.4f}")

    with open(os.path.join(EVAL_DIR, "data", "cases_master.json")) as f:
        cm = json.load(f)

    X_test = pd.read_csv(os.path.join(PROCESSED_DIR, "X_test.csv"))

    rows = []
    for card in cm["cards"]:
        uid = card["uid"]
        case = card["case"]
        idx = case["index"]

        # Confirm index correspondence for every card, not just the one
        # spot-checked by hand.
        real_row = scaler.inverse_transform(X_test.iloc[[idx]].values)[0]
        recorded = case["original_values"]
        recorded_vec = np.array([recorded[fn] for fn in feature_names])
        max_diff = float(np.max(np.abs(real_row - recorded_vec)))
        if max_diff > 1e-3:
            raise SystemExit(
                f"{uid}: test_index {idx} mismatch between the real thesis "
                f"X_test.csv and cases_master.json (max abs diff "
                f"{max_diff:.6f}) -- index correspondence assumption failed, "
                f"do not trust this reconciliation."
            )

        # Build the adjusted (physical-unit) vector: original values with
        # the recommended adjustments applied to the 5 selected features.
        adjusted = dict(recorded)
        for adj in case["adjustments"]:
            adjusted[adj["feature"]] = adj["suggested"]
        adjusted_vec = np.array([adjusted[fn] for fn in feature_names]).reshape(1, -1)
        adjusted_scaled = scaler.transform(adjusted_vec)

        pred = int(validator.predict(adjusted_scaled)[0])
        proba = validator.predict_proba(adjusted_scaled)[0]
        real_validator_ok = pred in TARGET_CLASSES

        rows.append({
            "uid": uid,
            "test_index": idx,
            "pair": card["pair"],
            "original_status_label": card["status"],  # confirmed/unconfirmed per study package
            "package_validator_ok": case["validator_ok"],  # reimplementation's verdict
            "real_thesis_validator_ok": real_validator_ok,  # thesis repo's own verifier
            "real_predicted_class_0based": pred,
            "real_proba_waste": round(float(proba[0]), 4),
            "real_proba_acceptable": round(float(proba[1]), 4),
            "real_proba_target": round(float(proba[2]), 4),
            "real_proba_inefficient": round(float(proba[3]), 4),
            "agree": case["validator_ok"] == real_validator_ok,
        })

    df = pd.DataFrame(rows)
    out_path = os.path.join(EVAL_DIR, "analysis", "verifier_reconciliation.csv")
    df.to_csv(out_path, index=False)
    print(f"\nWrote {out_path}\n")
    print(df.to_string(index=False))

    n_disagree = (~df["agree"]).sum()
    print(f"\n{n_disagree} of {len(df)} cards disagree between the study "
          f"package's reimplementation verifier and the thesis's real verifier.")
    if n_disagree == 0:
        print("All 12 verdicts match. §4.8 can state the original "
              "confirmed/unconfirmed labels are validated against the "
              "thesis's own verifier with no relabelling needed.")
    else:
        print("Disagreement found -- the analysis must be re-run with the "
              "corrected verifier_status before §4.8 is written.")


if __name__ == "__main__":
    main()
