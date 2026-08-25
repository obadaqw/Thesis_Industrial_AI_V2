"""Wilson score 95% confidence intervals for the confirmation-rate figures
quoted in ch5.tex, ch6.tex and paper2.tex.

Counts are read from the named artefacts rather than hardcoded, per the
remediation-pass rule against inventing numbers:
  - 3-tier engine, test split:      models/rca_evaluation_test.json
  - centroid ablation, test split:  models/rca_comparison_test.json
  - 3-tier engine, validation split: models/rca_comparison_val.json
"""
import json
from pathlib import Path
from statsmodels.stats.proportion import proportion_confint

ROOT = Path(__file__).resolve().parent.parent


def wilson(successes: int, n: int):
    lo, hi = proportion_confint(successes, n, alpha=0.05, method="wilson")
    return lo * 100, hi * 100


def main():
    rca_test = json.loads((ROOT / "models" / "rca_evaluation_test.json").read_text())
    comparison_test = json.loads((ROOT / "models" / "rca_comparison_test.json").read_text())
    comparison_val = json.loads((ROOT / "models" / "rca_comparison_val.json").read_text())

    # 3-tier engine, test split: 9 confirmed of 140 resolved
    x1, n1 = rca_test["validator_confirmed"], rca_test["tier_counts"]["tier1_resolved"]
    assert (x1, n1) == (comparison_test["3-tier RCA"]["validator_confirmed"], comparison_test["3-tier RCA"]["resolved"]), \
        "rca_evaluation_test.json and rca_comparison_test.json disagree on the 3-tier test-split count"
    lo1, hi1 = wilson(x1, n1)
    print(f"3-tier engine, test split: {x1}/{n1} = {100*x1/n1:.2f}%  Wilson 95% CI: [{lo1:.2f}%, {hi1:.2f}%]")

    # centroid ablation, test split: 14 confirmed of 140 resolved
    x2, n2 = comparison_test["Greedy"]["validator_confirmed"], comparison_test["Greedy"]["resolved"]
    lo2, hi2 = wilson(x2, n2)
    print(f"Centroid ablation, test split: {x2}/{n2} = {100*x2/n2:.2f}%  Wilson 95% CI: [{lo2:.2f}%, {hi2:.2f}%]")

    # 3-tier engine, validation split: 16 confirmed of 144 resolved
    x3, n3 = comparison_val["3-tier RCA"]["validator_confirmed"], comparison_val["3-tier RCA"]["resolved"]
    lo3, hi3 = wilson(x3, n3)
    print(f"3-tier engine, validation split: {x3}/{n3} = {100*x3/n3:.2f}%  Wilson 95% CI: [{lo3:.2f}%, {hi3:.2f}%]")


if __name__ == "__main__":
    main()
