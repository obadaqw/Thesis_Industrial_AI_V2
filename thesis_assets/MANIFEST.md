# Thesis Asset Manifest

One row per asset produced under `thesis_assets/`. `Proposed number` is left
blank for the author to fill in during writing (e.g. "Fig. 4.7", "Table 3.2").

Regenerate everything with `bash scripts/build_thesis_assets.sh`.
Note: `MANIFEST.md`, `CAPTIONS.md`, and `figures/appendix/README.md` are
hand-authored, not script-generated, and are NOT recreated by
`build_thesis_assets.sh` — do not delete them when regenerating.

---

## Chapter 1 — Introduction

### Figures

| Filename | Type | Section | Description | Script | Source | Split | Proposed # |
|---|---|---|---|---|---|---|---|
| `figures/ch1/fig_ch1_circularity_loop.{png,pdf}` | Figure | 1.3.2 Problem 2 | Conceptual (no measured values): (a) self-validation loop, criterion = objective; (b) independent verification breaking the loop | `generate_conceptual_figures.py` | n/a (structural) | n/a | Fig. 1.1 |
| `figures/ch1/fig_ch1_rq_map.{png,pdf}` | Figure | 1.4 Research Questions | Conceptual (no measured values): RQ1-RQ3 build the chain, RQ4 highlighted as the thesis's own question, RQ5 downstream | `generate_conceptual_figures.py` | n/a (structural) | n/a | Fig. 1.2 |

---

## Chapter 2 — Literature Review

### Figures

| Filename | Type | Section | Description | Script | Source | Split | Proposed # |
|---|---|---|---|---|---|---|---|
| `figures/ch2/fig_ch2_process_cycle.{png,pdf}` | Figure | 2.2.1 Process Fundamentals | Conceptual (no measured values): the 5-stage injection moulding cycle as a loop, each stage tagged with its governing parameter category | `generate_ch2_extra_figures.py` | n/a (structural) | n/a | Fig. 2.1 |
| `figures/ch2/fig_ch2_quality_classes.{png,pdf}` | Figure | 2.2.4 Quality Standards | Conceptual (no measured values): the four quality classes on the U0 number line, conforming band bracketed against the two non-conforming directions | `generate_ch2_extra_figures.py` | n/a (structural) | n/a | Fig. 2.2 |
| `figures/ch2/fig_ch2_xai_taxonomy.{png,pdf}` | Figure | 2.4.1 Taxonomy of Explanation Methods | Conceptual (no measured values): SHAP/LIME/counterfactual search plotted on the three taxonomy axes | `generate_ch2_extra_figures.py` | n/a (structural) | n/a | Fig. 2.3 |
| `figures/ch2/fig_ch2_cf_desiderata.{png,pdf}` | Figure | 2.4.4 Counterfactual Desiderata | Conceptual (no measured values): pentagon of the five desiderata with three labelled pairwise tensions | `generate_ch2_extra_figures.py` | n/a (structural) | n/a | Fig. 2.4 |
| `figures/ch2/fig_ch2_positioning_ladder.{png,pdf}` | Figure | 2.4.6 XAI in IM — the Gap | Conceptual (no measured values): staircase of precedents (Lee et al. -> ... -> Muaz et al. -> this thesis), each step's added contribution | `generate_ch2_extra_figures.py` | n/a (structural) | n/a | Fig. 2.5 |
| `figures/ch2/fig_ch2_muaz_comparison.{png,pdf}` | Figure | 2.4.6 XAI in IM — the Gap | Conceptual (no measured values): two-column comparison against Muaz et al. on sensing, deployment focus, validation criterion | `generate_ch2_extra_figures.py` | n/a (structural) | n/a | Fig. 2.6 |
| `figures/ch2/fig_ch2_concept_drift.{png,pdf}` | Figure | 2.6.3 Concept Drift | Conceptual (no measured values): four small panels sketching sudden/gradual/incremental/recurring drift shapes | `generate_ch2_extra_figures.py` | n/a (structural) | n/a | Fig. 2.7 |
| `figures/ch2/fig_ch2_validation_levels.{png,pdf}` | Figure | 2.7.3 Toward Independent Verification | Conceptual (no measured values): three levels of independence in validating a counterfactual, increasing rigour and cost | `generate_conceptual_figures.py` | n/a (structural) | n/a | Fig. 2.8 |

---

## Chapter 3 — Dataset and Preprocessing

### Figures

| Filename | Type | Section | Description | Script | Source | Split | Proposed # |
|---|---|---|---|---|---|---|---|
| `figures/ch3/fig_ch3_class_distribution.{png,pdf}` | Figure | 3.x Dataset | Grouped bar of class counts across train/val/test | `generate_thesis_figures.py` | `thesis_assets/data/class_distribution.json` | all | |
| `figures/ch3/fig_ch3_correlation_heatmap.{png,pdf}` | Figure | 3.x Dataset | 13x13 annotated Pearson correlation heatmap | `generate_thesis_figures.py` | `thesis_assets/data/correlation_matrix.csv` | train | |
| `figures/ch3/fig_ch3_feature_ranges.{png,pdf}` | Figure | 3.x Dataset | Standardised box plot of the 13 process parameters | `generate_thesis_figures.py` | `data/raw/raw_data.csv` | full | |
| `figures/ch3/fig_ch3_shap_lime_division.{png,pdf}` | Figure | 3.5.3 Rationale for the Hybrid Approach | Conceptual (no measured values): SHAP used only for which parameters, LIME used only for which direction | `generate_conceptual_figures.py` | n/a (structural) | n/a | Fig. 3.1 |
| `figures/ch3/fig_ch3_tier_cascade_algorithm.{png,pdf}` | Figure | 3.6.1 Counterfactual RCA Engine | Conceptual (no measured values): full Tier 0-3 cascade schematic, with the independent verifier's shared exit point | `generate_conceptual_figures.py` | n/a (structural) | n/a | Fig. 3.2 |
| `figures/ch3/fig_ch3_system_architecture.{png,pdf}` | Figure | 3.8 Implementation | Structural diagram (no measured values): (a) layered application — 8 Streamlit pages / 14 `src/` modules / persistence, with optional external services; (b) RCA critical path from raw cycle to operator output, with the independent verifier's circularity boundary marked | `generate_architecture_figure.py` | n/a (structural, not data-derived) | n/a | Fig. 3.3 |
| `figures/ch3/fig_ch3_expert_study_design.{png,pdf}` | Figure | 3.9.6 Expert Evaluation Sub-Study | Conceptual (no measured values): 12 cards as 6 matched pairs across 3 counterbalanced decks, blind rating, debrief disclosure | `generate_conceptual_figures.py` | n/a (structural) | n/a | Fig. 3.4 |

### Tables

| Filename | Type | Section | Description | Script | Source | Split | Proposed # |
|---|---|---|---|---|---|---|---|
| `tbl_ch3_feature_specification.{csv,md}` | Table | 3.x Dataset | 13 parameters: unit, min/max/mean/median/std | `export_thesis_tables.py` | `thesis_assets/data/feature_specification.json` | full (raw) | |
| `tbl_ch3_class_distribution.{csv,md}` | Table | 3.x Dataset | Class counts/pct, full dataset + per split | `export_thesis_tables.py` | `thesis_assets/data/class_distribution.json` | all | |
| `tbl_ch3_split_summary.{csv,md}` | Table | 3.x Dataset | Split sizes, proportions, seed, stratification check | `export_thesis_tables.py` | `thesis_assets/data/split_summary.json` | all | |
| `tbl_ch3_hyperparameter_provenance.{csv,md}` | Table | 3.x Model | RF hyperparameter mapping vs. Polenta et al. (2022) | `export_thesis_tables.py` | `docs/hyperparameter_provenance.md` | n/a | |
| `tbl_ch3_tree_depth.{csv,md}` | Table | 3.x Model | Configured vs. realised RF tree depth | `export_thesis_tables.py` | `models/tree_depth.json` | train | |

---

## Chapter 4 — Results

### Figures

| Filename | Type | Section | Description | Script | Source | Split | Proposed # |
|---|---|---|---|---|---|---|---|
| `figures/ch4/fig_ch4_algorithm_comparison.{png,pdf}` | Figure | 4.1 Model selection | 6-algorithm CV mean ± std, horizontal bar | `generate_thesis_figures.py` | `models/experiments.json` | train (CV) | |
| `figures/ch4/fig_ch4_confusion_matrix_test.{png,pdf}` | Figure | 4.1 Model selection | 4x4 confusion matrix, counts + row % | `generate_thesis_figures.py` | `models/test_evaluation.json` | test | |
| `figures/ch4/fig_ch4_per_class_vs_baseline.{png,pdf}` | Figure | 4.1 Model selection | Per-class precision/recall vs. Polenta et al. (2022) Table 10, RF row (protocol difference noted in caption) | `generate_thesis_figures.py` | `models/test_evaluation.json` + `POLENTA_TABLE10_RF` constant | test vs. paper 5-fold CV | |
| `figures/ch4/fig_ch4_shap_global_bar.{png,pdf}` | Figure | 4.2 XAI | Mean \|SHAP\| per feature, aggregated across classes | `generate_thesis_figures.py` | `thesis_assets/data/shap_global_importance.json` | train | |
| `figures/ch4/fig_ch4_shap_beeswarm.{png,pdf}` | Figure | 4.2 XAI | SHAP summary beeswarm, Target class, 200-sample draw | `generate_thesis_figures.py` | `XAIEngine` (live SHAP call) | train (sample) | |
| `figures/ch4/fig_ch4_shap_local_waterfall.{png,pdf}` | Figure | 4.2 XAI | 3-panel local SHAP waterfall (Waste/Inefficient/Target) | `generate_thesis_figures.py` | `thesis_assets/data/local_explanations.json` | test | |
| `figures/ch4/fig_ch4_lime_local.{png,pdf}` | Figure | 4.2 XAI | LIME coefficient bars, same 3 cases | `generate_thesis_figures.py` | `thesis_assets/data/local_explanations.json` | test | |
| `figures/ch4/fig_ch4_importance_method_comparison.{png,pdf}` | Figure | 4.2 XAI | SHAP vs. Relief vs. ANOVA rank slope chart | `generate_thesis_figures.py` | `thesis_assets/data/shap_vs_filters.json` | train / paper | |
| `figures/ch4/fig_ch4_tier_distribution.{png,pdf}` | Figure | 4.3 RCA | Stacked T1/T2/T3/already-acceptable bars across thresholds | `generate_thesis_figures.py` | `models/tier_sensitivity_test.json` | test | |
| `figures/ch4/fig_ch4_tradeoff_resolution_validator.{png,pdf}` | **Figure (central)** | 4.3 RCA | Resolution rate vs. validator agreement, default point annotated, raw counts labelled | `generate_thesis_figures.py` | `models/tier_sensitivity_test.json` | test | |
| `figures/ch4/fig_ch4_tradeoff_maxiter.{png,pdf}` | Figure | 4.3 RCA | Same trade-off vs. iteration budget | `generate_thesis_figures.py` | `models/tier_sensitivity_test.json` | test | |
| `figures/ch4/fig_ch4_method_comparison_metrics.{png,pdf}` | Figure | 4.3 RCA | 3-tier vs. ablation: proximity/sparsity/NN distance | `generate_thesis_figures.py` | `models/rca_comparison_test.json` | test | |
| `figures/ch4/fig_ch4_validator_by_split_method.{png,pdf}` | Figure | 4.3 RCA | Validator rate, both splits x both methods, McNemar p | `generate_thesis_figures.py` | `models/rca_comparison_{val,test}.json` | val + test | |
| `figures/ch4/fig_ch4_top_adjusted_features.{png,pdf}` | Figure | 4.3 RCA | Adjustment frequency, top-5 features | `generate_thesis_figures.py` | `models/rca_evaluation_test.json` | test | |
| `figures/ch4/fig_ch4_psi_sensitivity.{png,pdf}` | Figure | 4.4 Drift | PSI vs. synthetic shift magnitude, 13 features | `generate_thesis_figures.py` | `models/drift_validation.csv` | val (shifted) | |
| `figures/ch4/fig_ch4_expert_c1c5_diverging.png` | **Figure 4.16** | 4.8 Expert evaluation | Diverging stacked bars, C1–C5 case-rating items by reconciled verifier status | `Expert_Evaluation_assets/expert_evaluation/scripts/16_fig_table_425_reconciled.py` | `analysis/table_items_by_status_RECONCILED.csv` | expert-eval, 12 participants | Fig. 4.16 |
| `figures/ch4/fig_ch4_expert_c6_behavioural.png` | Figure | 4.8 Expert evaluation | Behavioural intention (C6) by reconciled verifier status | `.../scripts/15_reanalyze_reconciled.py` | `analysis/results_RECONCILED.json` | expert-eval | |
| `figures/ch4/fig_ch4_expert_scale_distributions.png` | Figure | 4.8 Expert evaluation | Explanation/trust/adoption diverging bars (E1–E8, T1–T7, A1–A5) | `.../scripts/07_analyze.py` | `analysis/results.json` (unaffected by reconciliation) | expert-eval | |

### Tables

| Filename | Type | Section | Description | Script | Source | Split | Proposed # |
|---|---|---|---|---|---|---|---|
| `tbl_ch4_algorithm_comparison.{csv,md}` | Table | 4.1 Model selection | 6 algorithms: CV mean/std, val acc/F1 | `export_thesis_tables.py` | `models/experiments.json` | train (CV) + val | |
| `tbl_ch4_test_performance.{csv,md}` | Table | 4.1 Model selection | Headline test-set metrics | `export_thesis_tables.py` | `models/test_evaluation.json` | test | |
| `tbl_ch4_per_class_metrics.{csv,md}` | Table | 4.1 Model selection | Precision/recall/support per class | `export_thesis_tables.py` | `models/test_evaluation.json` | test | |
| `tbl_ch4_confusion_matrix.{csv,md}` | Table | 4.1 Model selection | 4x4 confusion matrix with row/column totals | `export_thesis_tables.py` | `models/test_evaluation.json` | test | |
| `tbl_ch4_baseline_comparison.{csv,md}` | Table | 4.1 Model selection | This work vs. Polenta et al. RF, per class, with protocol-difference note | `export_thesis_tables.py` | `models/test_evaluation.json` + `POLENTA_TABLE10_RF` constant | test vs. paper 5-fold CV | |
| `tbl_ch4_shap_global_ranking.{csv,md}` | Table | 4.2 XAI | Features ranked by mean \|SHAP\| | `export_thesis_tables.py` | `thesis_assets/data/shap_global_importance.json` | train | |
| `tbl_ch4_importance_method_comparison.{csv,md}` | Table | 4.2 XAI | SHAP/impurity/Relief/ANOVA ranks + Spearman r | `export_thesis_tables.py` | `thesis_assets/data/shap_vs_impurity.json`, `shap_vs_filters.json` | train / paper | |
| `tbl_ch4_rca_summary.{csv,md}` | Table | 4.3 RCA | Resolution, tier counts, validator rate, both splits | `export_thesis_tables.py` | `models/rca_evaluation_{val,test}.json` | val + test | |
| `tbl_ch4_counterfactual_case.{csv,md}` | Table | 4.3 RCA | Confirmed worked case, engineering units | `export_thesis_tables.py` | `thesis_assets/data/counterfactual_case_table.csv` | test | |
| `tbl_ch4_method_comparison.{csv,md}` | Table | 4.3 RCA | All 5 metrics, both methods, both splits, McNemar p | `export_thesis_tables.py` | `models/rca_comparison_{val,test}.json` | val + test | |
| `tbl_ch4_tier_sensitivity.{csv,md}` | Table | 4.3 RCA | All 8 sweep configs, both splits | `export_thesis_tables.py` | `models/tier_sensitivity_{val,test}.json` | val + test | |
| `tbl_ch4_drift_sensitivity.{csv,md}` | Table | 4.4 Drift | PSI at each k-sigma per feature | `export_thesis_tables.py` | `models/drift_validation.csv` | val (shifted) | |
| `tbl_ch4_expert_items_by_status.csv` | **Table 4.25** | 4.8 Expert evaluation | C1–C5 Likert distributions (median/mean/SD/n1–n5) by reconciled verifier status | `Expert_Evaluation_assets/expert_evaluation/scripts/15_reanalyze_reconciled.py` | `data/responses.xlsx` + `analysis/verifier_reconciliation.csv` | expert-eval, 12 participants | Table 4.25 |

---

## Supporting data exhibits (`thesis_assets/data/`)

Not each of these renders as its own figure/table; several feed the figures
and tables above, and the rest are raw exhibits to cite directly in the
Chapter 4/5 narrative text (e.g. "LIME's top-5 features were stable across
all 10 re-runs; see `lime_stability.json`").

| Filename | Feeds | Description | Script | Split |
|---|---|---|---|---|
| `feature_specification.json` | Ch3 table/fig | Per-feature units + descriptive stats | `export_dataset_stats.py` | raw |
| `class_distribution.json` | Ch3 table/fig | Class counts/pct, full + per split | `export_dataset_stats.py` | all |
| `correlation_matrix.csv` | Ch3 fig | 13x13 Pearson correlation | `export_dataset_stats.py` | train |
| `split_summary.json` | Ch3 table | Split sizes/proportions/seed | `export_dataset_stats.py` | all |
| `shap_global_importance.json` | Ch4 table/fig | Mean \|SHAP\|, aggregated + per class | `export_xai_results.py` | train |
| `shap_vs_impurity.json` | Ch4 table | SHAP vs. RF impurity importance, Spearman r | `export_xai_results.py` | train |
| `shap_vs_filters.json` | Ch4 table/fig | SHAP vs. Relief/ANOVA (Polenta 2022 Figs 2-3) | `export_xai_results.py` | train / paper |
| `local_explanations.json` | Ch4 fig | 3 worked cases: raw values, proba, SHAP, LIME | `export_xai_results.py` | test |
| `shap_lime_agreement.json` | Narrative (4.2) | SHAP-LIME rank agreement, 50 test samples | `export_xai_results.py` | test |
| `lime_stability.json` | Narrative (4.2) | LIME repeatability, 10 runs on 1 fixed sample | `export_xai_results.py` | test |
| `xai_timing.json` | Narrative (4.2) | SHAP/LIME wall-clock timing, cache hit rate | `export_xai_results.py` | test |
| `counterfactual_cases.json` | Ch4 table | 3 worked RCA cases (confirmed/unconfirmed/tier-0) | `export_rca_cases.py` | test |
| `counterfactual_case_table.csv` | Ch4 table | Confirmed case, flattened | `export_rca_cases.py` | test |
| `unresolved_analysis.json` | Narrative (4.3) | 7 "unresolved" vs. 140 resolved cases compared | `export_rca_cases.py` | test |
| `process_capability.json` | Narrative (Ch5) | Cp/Cpk per feature (limits ASSUMED, see file) | `export_quality_modules.py` | full (raw) |
| `oee_simulation.json` | Narrative (Ch5) | One representative OEE scenario (Digital Twin) | `export_quality_modules.py` | test (replayed) |
| `traceability_sample.json` | Narrative (Ch5) | 5 demonstration audit-trail records (see provenance note in file) | `export_quality_modules.py` | test |
| `llm_report_sample.md` | Narrative (Ch5) | 1 verbatim Groq/Llama-3.3 shift-report exhibit (sample idx 39, same cycle as `tbl_ch4_counterfactual_case`) | `export_quality_modules.py` | test |

---

## Chapter 5 — Discussion (§5.2)

### Figures

| Filename | Type | Section | Description | Script | Source | Proposed # |
|---|---|---|---|---|---|---|
| `figures/ch5/fig_ch5_unjustified_counterfactual.{png,pdf}` | Figure | 5.2.1 Why Self-Validated Counterfactuals Overstate Resolution | Conceptual schematic (not to scale) illustrating the real, reported 0.829 mean nearest-neighbour distance: a counterfactual valid under the model but disconnected from the real conforming data manifold (Laugel et al.) | `generate_conceptual_figures.py` | n/a (structural; the 0.829 figure is real, see §4.5.2) | Fig. 5.1 |

---

## Chapter 5 — External-Validity Probe (§5.5.3)

Bounded probe on the ProBayes dataset (external, not vendored — see `scripts/replicate_probayes.py` docstring for the DOI), using the repository's real champion, verifier, three-tier engine and centroid-ablation baseline via the injectable-dependency parameters added to `src/counterfactual_rca.py`, `src/greedy_rca.py` and `src/xai_engine.py` for this purpose. Leave-one-experiment-out across the dataset's 13 non-conforming design points.

### Figures

| Filename | Type | Section | Description | Script | Source | Proposed # |
|---|---|---|---|---|---|---|
| `figures/ch5/fig_probayes_structure.{png,pdf}` | Figure | 5.5.3 | Label purity of all 47 design points; nominal vs. effective sample size | `generate_probayes_figures.py` | `thesis_assets/data/probayes_replication.json` | Fig. 5.2 |
| `figures/ch5/fig_probayes_gap.{png,pdf}` | Figure | 5.5.3 | Self-reported resolution vs. independent confirmation, reference dataset and ProBayes, at the default threshold | `generate_probayes_figures.py` | `thesis_assets/data/probayes_replication.json`, `models/tier_sensitivity_test.json` | Fig. 5.3 |
| `figures/ch5/fig_probayes_sweep.{png,pdf}` | Figure | 5.5.3 | Threshold sweep, both datasets — tunable frontier present on the reference dataset, absent (for the engine) on ProBayes | `generate_probayes_figures.py` | as above | Fig. 5.4 |
| `figures/ch5/fig_probayes_design_points.{png,pdf}` | Figure | 5.5.3 | Verifier confirmation by held-out design point at the default threshold | `generate_probayes_figures.py` | `thesis_assets/data/probayes_replication.json` | Fig. 5.5 |

### Data / Records

| Filename | Description | Script |
|---|---|---|
| `data/probayes_replication.json` | Every reported number for §5.5.3: dataset structure, leakage check, LOEO protocol/fold diagnostics, threshold sweep (engine + ablation, confirmed-of-resolved and confirmed-of-all-flagged both recorded), per-design-point confirmation at the default threshold | `replicate_probayes.py` |
| `data/probayes_records.csv` | Per-(design point, cycle, tau) raw outcome records underlying the JSON summary | `replicate_probayes.py` |

---

## Appendix

| Filename | Type | Description |
|---|---|---|
| `figures/appendix/README.md` | Instructions | List of 8 application pages to screenshot manually; cannot be produced by a script |

---

## Provenance note: Polenta et al. (2022) Table 10

`fig_ch4_per_class_vs_baseline` and `tbl_ch4_baseline_comparison` compare
this work against the **Random Forest row of Polenta et al. (2022), Table
10**, supplied by the author as an image and transcribed verbatim into the
`POLENTA_TABLE10_RF` constant in both `scripts/generate_thesis_figures.py`
and `scripts/export_thesis_tables.py`. The paper's own evaluation protocol
(samples summed across 5 folds of stratified CV over the full 1451-sample
dataset) differs from this work's single held-out test split (n=291); both
outputs carry that caveat directly in their caption/note. If the RF row
should be replaced or extended with other algorithms from Table 10, edit the
`POLENTA_TABLE10_RF` dict in both scripts and re-run
`scripts/build_thesis_assets.sh`.
