"""
counterfactual_rca.py — Counterfactual RCA: 3-Tier parameter-correction engine.

Distinct from rca_surrogate.py (Statistical Anomaly Monitor): that module flags
*which sensors / hardware components* deviate statistically; this module computes
*which parameter adjustments* would move a defective cycle into the conforming
region.  Tier-3 escalations here correspond to cycles where the anomaly monitor
typically reports structural / multi-sensor faults beyond correctable bounds.

Design decisions implemented:
  #7  SHAP SELECTS which features to adjust (top-k by |SHAP value for Target class|).
      LIME gives the DIRECTION (sign of local linear coefficient for Target class).
  #9  Three-tier strategy in order: T1 → T2 → T3 (escalation).
  #10 ROBUST T2: centroid of ≤15 nearest real good-quality samples; acceptance
      requires P(Acceptable) + P(Target) >= 0.55 (confidence margin).
  #11 Accepted counterfactual: model predicts class ∈ {1, 2}  (Acceptable OR Target).
  #12 Independent MLP validator (random_state=7, family != RF) confirms CF;
      validator_ok flag is returned to the caller/UI.

All counterfactual search is performed in MinMax-scaled space ([-1, 1]).
Physical bounds are enforced via np.clip at every iteration.
"""

import numpy as np
import pandas as pd
import joblib
import os
import warnings

from sklearn.neural_network import MLPClassifier
from sklearn.metrics.pairwise import euclidean_distances

warnings.filterwarnings("ignore")

BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models", "checkpoints")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")

# ── Hyper-parameters ──────────────────────────────────────────────────────────
TARGET_CLASSES       = {1, 2}   # model 0-based: 1=Acceptable, 2=Target
CONFIDENCE_THRESHOLD = 0.55     # P(Acceptable) + P(Target) to accept CF
T1_TOP_K             = 5        # SHAP selects top-5 features
T2_TOP_K             = 7        # Tier-2 adjusts top-7 features
T2_N_NEIGHBORS       = 15       # centroid of 15 nearest good samples
STEP                 = 0.02     # per-iteration step in scaled [-1,1] space
MAX_ITER             = 150      # max iterations per tier
LIME_SAMPLES         = 2000     # LIME perturbation budget
# ─────────────────────────────────────────────────────────────────────────────


class CounterfactualRCA:

    def __init__(
        self,
        confidence_threshold: float = CONFIDENCE_THRESHOLD,
        max_iter: int = MAX_ITER,
        t1_top_k: int = T1_TOP_K,
        t2_top_k: int = T2_TOP_K,
        t2_n_neighbors: int = T2_N_NEIGHBORS,
        model=None, scaler=None, feature_names=None,
        X_train=None, y_train=None, target_classes=None,
        target_class_label=None, validator=None, xai_engine=None,
    ):
        """
        model, scaler, feature_names, X_train, y_train, target_classes,
        target_class_label, validator, xai_engine: optional overrides so this
        engine can be run against a champion/dataset other than the thesis's
        own (e.g. an external-validity probe on a second dataset). Left at
        their defaults, every one of these falls back to the exact disk
        paths and hardcoded values used before this parameter existed, so
        default behaviour (and every existing computed result) is unchanged.
        """
        self.confidence_threshold = confidence_threshold
        self.max_iter             = max_iter
        self.t1_top_k             = t1_top_k
        self.t2_top_k             = t2_top_k
        self.t2_n_neighbors       = t2_n_neighbors
        self.target_classes       = set(target_classes) if target_classes is not None else set(TARGET_CLASSES)
        # Class label SHAP/LIME attribute toward, and LIME's `label` argument.
        # Coincide at 2 by default (both index into 0-based class labels).
        self.target_class_label   = target_class_label if target_class_label is not None else 2

        print("🔬 Initializing Counterfactual RCA (3-Tier Robust)...")

        self.model        = model if model is not None else joblib.load(os.path.join(MODELS_DIR, "current_model.pkl"))
        self.scaler       = scaler if scaler is not None else joblib.load(os.path.join(MODELS_DIR, "scaler.pkl"))
        self.feature_names = feature_names if feature_names is not None else joblib.load(os.path.join(MODELS_DIR, "feature_names.pkl"))

        if X_train is not None and y_train is not None:
            self.X_train = np.asarray(X_train)
            self.y_train = np.asarray(y_train)
        else:
            # Scaled training data
            X_train_df = pd.read_csv(os.path.join(PROCESSED_DIR, "X_train.csv"))
            y_train_raw = pd.read_csv(os.path.join(PROCESSED_DIR, "y_train.csv")).values.ravel()
            self.y_train = y_train_raw - 1 if y_train_raw.min() > 0 else y_train_raw
            self.X_train = X_train_df.values

        # Good samples for Tier-2 anchor (target_classes, e.g. Acceptable=1/Target=2 0-based)
        good_mask = np.isin(self.y_train, list(self.target_classes))
        self.good_samples = self.X_train[good_mask]
        print(f"   T2 good-sample pool: {len(self.good_samples)} samples")

        # XAI engine (SHAP + LIME) — imported here to avoid circular deps
        if xai_engine is not None:
            self.xai = xai_engine
        else:
            from xai_engine import XAIEngine
            self.xai = XAIEngine(
                model=self.model,
                X_train=pd.DataFrame(self.X_train, columns=self.feature_names),
                target_class_idx=self.target_class_label,
            )

        # Independent MLP validator — different family (not RF), different seed
        if validator is not None:
            self.validator = validator
        else:
            print("   Training independent MLP validator (seed=7)…")
            self.validator = MLPClassifier(
                hidden_layer_sizes=(100, 50), max_iter=1000,
                random_state=7, early_stopping=True, n_iter_no_change=20
            )
            self.validator.fit(self.X_train, self.y_train)
            print(f"   Validator train acc: {self.validator.score(self.X_train, self.y_train):.4f}")

        print("✅ CounterfactualRCA ready.")

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _confidence(self, x_scaled):
        """P(Acceptable) + P(Target) (or, generally, sum of P(target_classes)) for a single scaled vector."""
        proba = self.model.predict_proba(x_scaled.reshape(1, -1))[0]
        return float(sum(proba[c] for c in self.target_classes))

    def _is_accepted(self, x_scaled):
        return self._confidence(x_scaled) >= self.confidence_threshold

    def _validate(self, x_scaled):
        """Independent MLP validator: True if it also predicts a target class."""
        pred = int(self.validator.predict(x_scaled.reshape(1, -1))[0])
        return pred in self.target_classes

    def _build_adjustments(self, x_real_df, cf_scaled, feature_indices):
        """Produce list of {feature, current, suggested, delta, direction} dicts."""
        cf_real = self.scaler.inverse_transform(cf_scaled.reshape(1, -1))[0]
        x_real  = x_real_df.values[0]
        result  = []
        for idx in feature_indices:
            fname  = self.feature_names[idx]
            curr   = round(float(x_real[idx]), 4)
            sugg   = round(float(cf_real[idx]), 4)
            delta  = round(sugg - curr, 4)
            result.append({
                "feature":   fname,
                "current":   curr,
                "suggested": sugg,
                "delta":     delta,
                "direction": "↑" if delta > 0 else ("↓" if delta < 0 else "—"),
            })
        return sorted(result, key=lambda r: abs(r["delta"]), reverse=True)

    # ── Tier 1: SHAP selects · LIME directs ──────────────────────────────────

    def _tier1(self, x_scaled):
        x    = x_scaled.copy()
        x_df = pd.DataFrame([x], columns=self.feature_names)

        shap_vals = self.xai._get_shap_values(x_df)
        top_idx   = np.argsort(np.abs(shap_vals))[-self.t1_top_k:]

        top_names = [self.feature_names[i] for i in top_idx]
        try:
            lime_coeffs = self.xai.get_lime_directions(
                x_df, top_names, label=self.target_class_label, num_samples=LIME_SAMPLES
            )
        except Exception:
            lime_coeffs = {}

        directions = {}
        for idx in top_idx:
            fname = self.feature_names[idx]
            coeff = lime_coeffs.get(fname, 0.0)
            if coeff == 0.0:
                coeff = float(shap_vals[idx])
            directions[idx] = float(np.sign(coeff)) if coeff != 0 else 1.0

        for _ in range(self.max_iter):
            for idx, d in directions.items():
                x[idx] += d * STEP
            x = np.clip(x, -1.0, 1.0)
            if self._is_accepted(x):
                return {"success": True, "cf_scaled": x,
                        "feature_indices": top_idx.tolist()}

        return {"success": False}

    # ── Tier 2: Nearest-neighbour anchored ───────────────────────────────────

    def _tier2(self, x_scaled):
        dists    = euclidean_distances([x_scaled], self.good_samples)[0]
        nn_idx   = np.argsort(dists)[:self.t2_n_neighbors]
        centroid = self.good_samples[nn_idx].mean(axis=0)

        gap     = np.abs(centroid - x_scaled)
        top_idx = np.argsort(gap)[-self.t2_top_k:]

        x = x_scaled.copy()
        for _ in range(self.max_iter):
            for idx in top_idx:
                d = np.sign(centroid[idx] - x[idx])
                x[idx] += d * STEP
            x = np.clip(x, -1.0, 1.0)
            if self._is_accepted(x):
                return {"success": True, "cf_scaled": x,
                        "feature_indices": top_idx.tolist()}

        return {"success": False}

    # ── Public API ────────────────────────────────────────────────────────────

    def analyze(self, x_real_df):
        """
        Input:  DataFrame (1 row) with real (unscaled) sensor values.
        Output: dict with keys:
            tier          int   0=already good, 1=T1 resolved, 2=T2 resolved, 3=escalate
            status        str   'already_acceptable' | 'resolved' | 'escalate'
            prediction    int   model class 0-3 for the INPUT sample
            proba         list  full probability vector for the INPUT sample
            confidence    float P(Acceptable)+P(Target) for the INPUT sample
            adjustments   list  [{feature, current, suggested, delta, direction}]
            validator_ok  bool  independent MLP confirms counterfactual
            message       str   human-readable summary
        """
        x_scaled = self.scaler.transform(x_real_df)[0]
        proba    = self.model.predict_proba(x_scaled.reshape(1, -1))[0]
        pred     = int(self.model.predict(x_scaled.reshape(1, -1))[0])
        conf     = float(sum(proba[c] for c in self.target_classes))

        # ── Tier 0: already acceptable ────────────────────────────────────
        if self._is_accepted(x_scaled):
            return {
                "tier": 0, "status": "already_acceptable",
                "prediction": pred, "proba": proba.tolist(), "confidence": conf,
                "adjustments": [], "validator_ok": True, "cf_scaled": None,
                "message": (f"Part meets quality threshold "
                            f"(P{{Acc,Target}}={conf:.1%}).")
            }

        # ── Tier 1 ────────────────────────────────────────────────────────
        r1 = self._tier1(x_scaled)
        if r1["success"]:
            adj = self._build_adjustments(x_real_df, r1["cf_scaled"],
                                          r1["feature_indices"])
            vok = self._validate(r1["cf_scaled"])
            cf_conf = self._confidence(r1["cf_scaled"])
            return {
                "tier": 1, "status": "resolved",
                "prediction": pred, "proba": proba.tolist(), "confidence": conf,
                "adjustments": adj, "validator_ok": vok,
                "cf_confidence": round(cf_conf, 4), "cf_scaled": r1["cf_scaled"],
                "message": (f"Tier 1 (SHAP+LIME): {self.t1_top_k} adjustments found. "
                            f"CF confidence={cf_conf:.1%}. "
                            f"Validator: {'✅ Confirmed' if vok else '⚠️ Unconfirmed'}.")
            }

        # ── Tier 2 ────────────────────────────────────────────────────────
        r2 = self._tier2(x_scaled)
        if r2["success"]:
            adj = self._build_adjustments(x_real_df, r2["cf_scaled"],
                                          r2["feature_indices"])
            vok = self._validate(r2["cf_scaled"])
            cf_conf = self._confidence(r2["cf_scaled"])
            return {
                "tier": 2, "status": "resolved",
                "prediction": pred, "proba": proba.tolist(), "confidence": conf,
                "adjustments": adj, "validator_ok": vok,
                "cf_confidence": round(cf_conf, 4), "cf_scaled": r2["cf_scaled"],
                "message": (f"Tier 2 (NN-Anchored, {self.t2_n_neighbors} neighbors): "
                            f"{self.t2_top_k} adjustments found. "
                            f"CF confidence={cf_conf:.1%}. "
                            f"Validator: {'✅ Confirmed' if vok else '⚠️ Unconfirmed'}.")
            }

        # ── Tier 3: escalation ────────────────────────────────────────────
        return {
            "tier": 3, "status": "escalate",
            "prediction": pred, "proba": proba.tolist(), "confidence": conf,
            "adjustments": [], "validator_ok": False, "cf_confidence": 0.0,
            "cf_scaled": None,
            "message": ("No parameter adjustment can resolve this defect within "
                        "physical bounds. Structural root cause — "
                        "manual inspection required.")
        }


if __name__ == "__main__":
    import warnings
    warnings.filterwarnings("ignore")

    rca = CounterfactualRCA()

    scaler       = joblib.load(os.path.join(MODELS_DIR, "scaler.pkl"))
    feature_names = joblib.load(os.path.join(MODELS_DIR, "feature_names.pkl"))
    X_val_scaled  = pd.read_csv(os.path.join(PROCESSED_DIR, "X_val.csv"))
    y_val_raw     = pd.read_csv(os.path.join(PROCESSED_DIR, "y_val.csv")).values.ravel()
    y_val = y_val_raw - 1 if y_val_raw.min() > 0 else y_val_raw

    # Pick first defect sample (not already Acceptable/Target)
    defect_idx = int(np.where(~np.isin(y_val, list(TARGET_CLASSES)))[0][0])
    sample_real = pd.DataFrame(
        scaler.inverse_transform(X_val_scaled.iloc[[defect_idx]]),
        columns=feature_names
    )

    print(f"\n🧪 Analyzing defect sample (original quality {y_val[defect_idx]+1})...")
    result = rca.analyze(sample_real)

    print(f"\nTier:       {result['tier']}")
    print(f"Status:     {result['status']}")
    print(f"Confidence: {result['confidence']:.1%}")
    print(f"Message:    {result['message']}")
    if result['adjustments']:
        print("\nAdjustments:")
        for a in result['adjustments']:
            print(f"  {a['direction']} {a['feature']}: {a['current']} → {a['suggested']} (Δ={a['delta']})")
    print(f"\nValidator OK: {result['validator_ok']}")
