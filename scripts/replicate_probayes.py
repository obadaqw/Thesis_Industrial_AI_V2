#!/usr/bin/env python3
"""
replicate_probayes.py
=====================
External-validity probe: run the thesis framework unchanged on a second,
independent injection-moulding dataset.

Dataset
-------
ProBayes (SKZ German Plastics Centre + Fraunhofer IPA, 2021/2022)
DOI 10.23728/b2share.03133fb279294389a15baefd55e4257a  (CC-BY 4.0)
564 parts, KraussMaffei 160-750PX, 'warpage shell', PP and ABS(70% recyclate).

Place `dataset.parquet` at  data/external/probayes/dataset.parquet

Why the protocol is not the thesis 60/20/20 split
-------------------------------------------------
All 47 experimental points in this dataset are LABEL-PURE: each design point is
either 100% OK or 100% NOK. The label is a deterministic function of the DoE
setpoint combination. Under a stratified 60/20/20 split, replicates of the same
design point land in both training and test and both models reach test accuracy
1.0000. This script asserts that fact (Stage 1) and then uses
leave-one-experiment-out instead (Stage 2).

  !!  ENGINE ADAPTER  !!
  The counterfactual engine and verifier MUST be imported from the repository.
  Fill in the adapter section below. Do NOT reimplement the engine here — a
  reconstruction from prose is not the system under evaluation.

Usage
-----
    python scripts/replicate_probayes.py \
        --data data/external/probayes/dataset.parquet \
        --out  thesis_assets/data/probayes_replication.json
"""
from __future__ import annotations

import argparse
import json
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import MinMaxScaler
from statsmodels.stats.proportion import proportion_confint

warnings.filterwarnings("ignore")

SEED_RF = 42
SEED_MLP = 7
TAUS = [0.55, 0.65, 0.75, 0.85, 0.95]

# Class convention for this dataset: LBL_NOK == 0 means conforming (verified
# against load_probayes()'s own "y = LBL_NOK, 1 = non-conforming" comment
# below, and re-asserted at runtime in build_verifier() against the fitted
# classifier's own .classes_ order, since a silent mismatch here would
# invert every number the probe reports).
CONFORMING_CLASSES = {0}

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from model_factory import get_model_architecture          # noqa: E402
from counterfactual_rca import CounterfactualRCA           # noqa: E402
from greedy_rca import GreedyCounterfactual                # noqa: E402


class _NoOpScaler:
    """Identity stand-in for CounterfactualRCA/GreedyCounterfactual's
    `scaler` attribute. Both classes' search methods (_tier1, _tier2,
    _search) operate entirely in already-scaled space and never touch
    `self.scaler` — it is only used by their public analyze() wrapper
    (real-unit transform) and by _build_adjustments (real-unit reporting),
    neither of which this adapter calls, since the LOEO loop below already
    hands the engine pre-scaled vectors and reads the scaled counterfactual
    back directly. Supplied so construction never has to load the thesis's
    own (irrelevant) scaler.pkl from disk for a different dataset."""

    def transform(self, X):
        return np.asarray(X)

    def inverse_transform(self, X):
        return np.asarray(X)


# =====================================================================
# ENGINE ADAPTER — wired to the repository's real implementation.
# =====================================================================
def build_champion(X_train, y_train):
    """Fitted Random Forest champion, hyperparameters verbatim from
    src/model_factory.py's "RF" entry (thesis Sec 3.4.3 configuration,
    adopted from Polenta et al. 2022 with the deviations documented
    there) — not reimplemented, the same factory function the thesis's
    own training pipeline calls."""
    model = get_model_architecture("RF")
    model.fit(X_train, y_train)
    return model


def build_verifier(X_train, y_train):
    """Fitted independent MLP verifier, hyperparameters verbatim from
    src/counterfactual_rca.py's CounterfactualRCA.__init__ (different
    model family from the champion, seed 7, early stopping). No
    standalone factory function exists for it in the repository (it is
    inlined in that constructor), so it is reproduced here verbatim
    rather than altered or reimplemented as a different algorithm."""
    verifier = MLPClassifier(
        hidden_layer_sizes=(100, 50), max_iter=1000,
        random_state=SEED_MLP, early_stopping=True, n_iter_no_change=20,
    )
    verifier.fit(X_train, y_train)
    # Runtime check of the class-convention assumption baked into
    # CONFORMING_CLASSES / p_conforming: for a binary classifier fit on
    # {0, 1}, sklearn's .classes_ is the sorted unique label array, so
    # column index == class label and column 0 == class label 0.
    assert list(verifier.classes_) == [0, 1], (
        f"Unexpected verifier.classes_ {verifier.classes_!r} — the "
        f"column-0-is-conforming assumption in p_conforming() does not "
        f"hold; do not trust downstream numbers until this is resolved."
    )
    return verifier


_engine_cache: dict = {}
_ablation_cache: dict = {}
# Set once in main() from load_probayes()'s own `feats` list, so the search
# uses the real E77 parameter names rather than synthetic placeholders.
_FEATURE_NAMES: list[str] | None = None


def _get_engine(champion, X_train, y_train, tau, n_features):
    key = (id(champion), tau)
    if key not in _engine_cache:
        names = _FEATURE_NAMES if _FEATURE_NAMES is not None else [f"f{i}" for i in range(n_features)]
        _engine_cache[key] = CounterfactualRCA(
            confidence_threshold=tau,
            model=champion,
            scaler=_NoOpScaler(),
            feature_names=names,
            X_train=X_train, y_train=y_train,
            target_classes=CONFORMING_CLASSES,
            target_class_label=0,
        )
    return _engine_cache[key]


def _get_ablation(champion, X_train, y_train, tau, n_features):
    key = (id(champion), tau)
    if key not in _ablation_cache:
        names = _FEATURE_NAMES if _FEATURE_NAMES is not None else [f"f{i}" for i in range(n_features)]
        _ablation_cache[key] = GreedyCounterfactual(
            confidence_threshold=tau,
            model=champion,
            scaler=_NoOpScaler(),
            feature_names=names,
            X_train=X_train, y_train=y_train,
            target_classes=CONFORMING_CLASSES,
        )
    return _ablation_cache[key]


def run_counterfactual_engine(x, champion, X_train, y_train, tau):
    """Run the repository's real three-tier engine (src/counterfactual_rca.py
    CounterfactualRCA) on ONE already-scaled instance, calling its private
    _tier1/_tier2 search methods directly rather than its public analyze()
    wrapper, since analyze() expects a real-unit DataFrame and this adapter
    (like the rest of this LOEO loop) already works in MinMax-scaled space.
    This is the same tier-search algorithm analyze() delegates to; nothing
    here is reimplemented.

    Returns None (unresolved) or {"counterfactual": np.ndarray, "tier": int,
    "cost": float}, cost = L2 distance moved in scaled space.
    """
    engine = _get_engine(champion, X_train, y_train, tau, x.shape[0])
    if engine._is_accepted(x):
        return {"counterfactual": x.copy(), "tier": 0, "cost": 0.0}

    r1 = engine._tier1(x)
    if r1["success"]:
        cf = r1["cf_scaled"]
        return {"counterfactual": cf, "tier": 1, "cost": float(np.linalg.norm(x - cf))}

    r2 = engine._tier2(x)
    if r2["success"]:
        cf = r2["cf_scaled"]
        return {"counterfactual": cf, "tier": 2, "cost": float(np.linalg.norm(x - cf))}

    return None


def run_ablation_baseline(x, champion, X_train, y_train, tau):
    """Run the repository's real centroid-ablation baseline
    (src/greedy_rca.py GreedyCounterfactual._search) on ONE already-scaled
    instance. Same rationale as run_counterfactual_engine above for calling
    the private search method rather than analyze()."""
    ablation = _get_ablation(champion, X_train, y_train, tau, x.shape[0])
    if ablation._is_accepted(x):
        return {"counterfactual": x.copy(), "tier": 0, "cost": 0.0}

    r = ablation._search(x)
    if r["success"]:
        cf = r["cf_scaled"]
        return {"counterfactual": cf, "tier": 1, "cost": float(np.linalg.norm(x - cf))}

    return None


def p_conforming(model, X_query):
    """P(conforming) under this dataset's class convention: LBL_NOK == 0
    means conforming (see CONFORMING_CLASSES above and the runtime check
    in build_verifier()), so column 0 of predict_proba is P(conforming)."""
    X_query = np.atleast_2d(X_query)
    return model.predict_proba(X_query)[:, 0]


# =====================================================================
# Data
# =====================================================================
def load_probayes(path: Path):
    df = pd.read_parquet(path)
    df["day"] = df["MET_Timestamp"].dt.date.astype(str)
    df["design_point"] = df["day"] + "|" + df["MET_ExperimentNumber"]

    e77 = [c for c in df.columns if c.startswith("E77_")]
    feats = [c for c in e77 if df[c].isna().sum() == 0 and df[c].nunique() > 1]

    X = df[feats].astype(float)
    y = df["LBL_NOK"].astype(int).to_numpy()      # 1 = non-conforming
    groups = df["design_point"].to_numpy()
    return df, X, y, groups, feats


def assert_label_purity(df):
    """Stage 1: establish the structural fact that governs the protocol."""
    per_point = df.groupby("design_point")["LBL_NOK"].mean()
    pure = ((per_point == 0) | (per_point == 1)).sum()
    return {
        "n_points": int(len(per_point)),
        "n_pure": int(pure),
        "purity": float(pure / len(per_point)),
        "n_nonconforming_points": int((per_point == 1).sum()),
        "n_conforming_points": int((per_point == 0).sum()),
    }


def leakage_check(X, y):
    """Stage 1b: demonstrate that the thesis split protocol is void here."""
    idx = np.arange(len(y))
    tr, rest = train_test_split(idx, test_size=0.4, stratify=y, random_state=SEED_RF)
    _, te = train_test_split(rest, test_size=0.5, stratify=y[rest], random_state=SEED_RF)
    sc = MinMaxScaler(feature_range=(-1, 1)).fit(X.iloc[tr])
    Xtr, Xte = sc.transform(X.iloc[tr]), sc.transform(X.iloc[te])
    champ = build_champion(Xtr, y[tr])
    ver = build_verifier(Xtr, y[tr])
    return {
        "protocol": "thesis-standard 60/20/20 stratified, seed 42",
        "rf_test_accuracy": float(accuracy_score(y[te], champ.predict(Xte))),
        "mlp_test_accuracy": float(accuracy_score(y[te], ver.predict(Xte))),
        "verdict": "void if accuracies are ~1.0 — design-point identity leaks",
    }


# =====================================================================
# Stage 2 — leave-one-experiment-out
# =====================================================================
def leave_one_experiment_out(df, X, y, groups):
    import time
    nc_points = sorted(df.loc[df.LBL_NOK == 1, "design_point"].unique())
    records, fold_diag = [], []

    for fold_i, held in enumerate(nc_points, 1):
        t_fold = time.time()
        tr = groups != held
        sc = MinMaxScaler(feature_range=(-1, 1)).fit(X[tr])
        Xtr, Xte = sc.transform(X[tr]), sc.transform(X[~tr])
        ytr, yte = y[tr], y[~tr]

        champion = build_champion(Xtr, ytr)
        verifier = build_verifier(Xtr, ytr)

        flagged = champion.predict(Xte) == 1
        fold_diag.append({
            "design_point": held,
            "n_cycles": int(len(yte)),
            "n_flagged": int(flagged.sum()),
            "champion_recall": float(flagged.mean()),
        })
        print(f"[fold {fold_i}/{len(nc_points)}] held={held} "
              f"n_cycles={len(yte)} n_flagged={int(flagged.sum())}", flush=True)
        if flagged.sum() == 0:
            continue

        X_flagged = Xte[flagged]
        for tau in TAUS:
            for i, x in enumerate(X_flagged):
                eng = run_counterfactual_engine(x, champion, Xtr, ytr, tau)
                abl = run_ablation_baseline(x, champion, Xtr, ytr, tau)
                rec = {"design_point": held, "cycle": i, "tau": tau,
                       "eng_resolved": int(eng is not None),
                       "eng_tier": eng["tier"] if eng else None,
                       "eng_confirmed": 0, "abl_resolved": int(abl is not None),
                       "abl_confirmed": 0}
                if eng is not None:
                    rec["eng_confirmed"] = int(
                        p_conforming(verifier, eng["counterfactual"])[0] >= tau)
                if abl is not None:
                    rec["abl_confirmed"] = int(
                        p_conforming(verifier, abl["counterfactual"])[0] >= tau)
                records.append(rec)
            print(f"  [fold {fold_i}/{len(nc_points)}] tau={tau} done "
                  f"({time.time() - t_fold:.0f}s elapsed this fold)", flush=True)

    return pd.DataFrame(records), fold_diag


def summarise(R: pd.DataFrame):
    rows = []
    for tau in TAUS:
        s = R[R.tau == tau]
        if s.empty:
            continue
        b = int(((s.eng_confirmed == 1) & (s.abl_confirmed == 0)).sum())
        c = int(((s.eng_confirmed == 0) & (s.abl_confirmed == 1)).sum())
        p = 1.0 if b + c == 0 else float(binomtest(b, b + c, 0.5).pvalue)
        by_pt = s.groupby("design_point").eng_confirmed.max()
        k, n = int(by_pt.sum()), int(len(by_pt))
        lo, hi = proportion_confint(k, n, method="wilson")
        rows.append({
            "tau": tau,
            "resolution": float(s.eng_resolved.mean()),
            "confirmation": float(s.eng_confirmed.mean()),
            "conf_given_res": float(s.eng_confirmed.sum() / max(s.eng_resolved.sum(), 1)),
            "ablation_resolution": float(s.abl_resolved.mean()),
            "ablation_confirmation": float(s.abl_confirmed.mean()),
            "mcnemar_b": b, "mcnemar_c": c, "mcnemar_p": p,
            "points_with_confirmation": k, "n_points": n,
            "design_point_wilson_ci_95": [float(lo), float(hi)],
            "tier_counts": {str(t): int(v) for t, v in
                            s[s.eng_resolved == 1].eng_tier.value_counts().items()},
        })
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path,
                    default=Path("data/external/probayes/dataset.parquet"))
    ap.add_argument("--out", type=Path,
                    default=Path("thesis_assets/data/probayes_replication.json"))
    ap.add_argument("--records", type=Path,
                    default=Path("thesis_assets/data/probayes_records.csv"))
    ap.add_argument("--skip-leakage-check", action="store_true")
    args = ap.parse_args()

    df, X, y, groups, feats = load_probayes(args.data)
    global _FEATURE_NAMES
    _FEATURE_NAMES = feats
    purity = assert_label_purity(df)
    print(f"rows {len(y)} | non-conforming {y.sum()} ({y.mean():.1%}) | "
          f"design points {purity['n_points']} | label purity {purity['purity']:.0%}")
    if purity["purity"] < 1.0:
        print("WARNING: label purity < 1.0 — re-examine whether LOEO is still required.")

    out = {
        "_provenance": {"generator": "scripts/replicate_probayes.py",
                        "seed_rf": SEED_RF, "seed_mlp": SEED_MLP,
                        "engine": "repository implementation via adapter"},
        "dataset": {
            "name": "ProBayes",
            "doi": "10.23728/b2share.03133fb279294389a15baefd55e4257a",
            "licence": "CC-BY 4.0",
            "n_rows": int(len(y)), "n_nonconforming": int(y.sum()),
            "n_features_used": len(feats), "features": feats,
            **purity,
        },
    }
    if not args.skip_leakage_check:
        out["leakage_check"] = leakage_check(X, y)
        print(f"leakage check: RF {out['leakage_check']['rf_test_accuracy']:.4f} "
              f"MLP {out['leakage_check']['mlp_test_accuracy']:.4f}")

    R, fold_diag = leave_one_experiment_out(df, X, y, groups)
    args.records.parent.mkdir(parents=True, exist_ok=True)
    R.to_csv(args.records, index=False)

    out["protocol"] = {"name": "leave-one-experiment-out", "folds": fold_diag,
                       "n_points_contributing": int(R.design_point.nunique()),
                       "n_flagged_cycles": int(R[R.tau == TAUS[0]].shape[0])}
    out["sweep"] = summarise(R)
    out["per_design_point_tau_min"] = (
        R[R.tau == TAUS[0]].groupby("design_point")
         .agg(flagged=("eng_confirmed", "size"), confirmed=("eng_confirmed", "sum"))
         .reset_index().to_dict("records"))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=2))
    print(f"\nwrote {args.out}")
    for r in out["sweep"]:
        print(f"  tau {r['tau']:.2f}  resolution {r['resolution']:7.2%}  "
              f"confirmation {r['confirmation']:7.2%}  "
              f"design points {r['points_with_confirmation']}/{r['n_points']}")


if __name__ == "__main__":
    main()
