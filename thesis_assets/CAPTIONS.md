# Draft Captions

Draft captions for every figure and table in `thesis_assets/`, ready for
inclusion with light editing. Each states what is shown, the data split, and
the source artifact, per `MANIFEST.md`. Figure/table numbers are left as
`[Fig. X.Y]` / `[Table X.Y]` placeholders for the author to assign.

---

## Chapter 1 Figures

**fig_ch1_circularity_loop** — Fig. 1.1. Conceptual schematic, not derived
from measured data. (a) Self-validation: the model that generates a
counterfactual is the same model that judges it, so the criterion and the
objective coincide and the reported "validity" is a self-report. (b)
Independent verification, as used in this thesis: a different model, of a
different family and seed, judges the counterfactual without having taken
any part in generating it, which breaks the loop.

**fig_ch1_rq_map** — Fig. 1.2. Conceptual map, not derived from measured
data. RQ1–RQ3 build the predictive-explanatory-corrective chain and are
expected, in advance, to be answerable in the affirmative. RQ4 — highlighted,
and the thesis's own question — asks whether that chain's output can be
believed, with an answer not known in advance. RQ5 integrates the artefacts
from RQ1–RQ4 into the Quality 4.0 deployment layer.

---

## Chapter 2 Figures

**fig_ch2_process_cycle** — Fig. 2.1. Conceptual diagram, not derived from
measured data. The five sequential stages of the injection moulding cycle,
with the broad category of process parameters each stage governs. The cycle
repeats continuously in production.

**fig_ch2_quality_classes** — Fig. 2.2. Conceptual diagram, not derived from
measured data. The four quality classes positioned on the U0 scale, with the
conforming band {Acceptable, Target} bracketed against the two
non-conforming directions — Waste (under-spec) and Inefficient (over-spec)
— which are not the same kind of failure.

**fig_ch2_xai_taxonomy** — Fig. 2.3. Conceptual diagram, not derived from
measured data. The methods used in this thesis positioned on the three
taxonomy axes (intrinsic/post-hoc, model-specific/agnostic, local/global).
All three are post-hoc. TreeSHAP is model-specific; LIME and the
counterfactual search are model-agnostic. SHAP is used at both scope levels;
LIME and the counterfactual search operate locally, per cycle.

**fig_ch2_cf_desiderata** — Fig. 2.4. Conceptual diagram, not derived from
measured data. Three pairwise tensions among the five counterfactual
desiderata (Proximity↔Plausibility, Sparsity↔Validity,
Actionability↔Proximity). No single search configuration optimises all five
simultaneously; Chapter 3's tier cascade is one explicit choice of trade-off
order.

**fig_ch2_positioning_ladder** — Fig. 2.5. Conceptual diagram, not derived
from measured data. Precedents ordered by closeness to this thesis (Lee et
al. → Gim & Rhee → Gim & Turng → Gim et al. (IMC-XAI) → Muaz et al. → this
thesis), each adding one capability the previous step lacked. The remaining
gap this thesis closes is independent verification of correctness, not
merely agreement between explanation methods.

**fig_ch2_muaz_comparison** — Fig. 2.6. Conceptual diagram, not derived from
measured data. The three differences that separate this thesis from Muaz et
al., its closest precedent: sensing modality, deployment focus, and
validation criterion.

**fig_ch2_concept_drift** — Fig. 2.7. Conceptual diagram, not derived from
measured data. The four drift patterns of Gama et al. (sudden, gradual,
incremental, recurring). Each shape can arise from either real or virtual
drift; the shape alone does not distinguish which is occurring.

**fig_ch2_validation_levels** — Fig. 2.8. Conceptual diagram, not derived
from measured data. The three levels of independence in validating a
counterfactual (distributional grounding, independent model verification,
process verification), in order of increasing rigour and cost. This thesis
applies Level 2; Level 3 is identified as the principal item of future work.

---

## Chapter 3 Figures

**fig_ch3_class_distribution** — [Fig. X.Y]. Class-count distribution of the
injection-molding dataset across the training, validation, and test splits.
Bars are grouped by quality class (Waste, Acceptable, Target, Inefficient)
and coloured by split. Source: `thesis_assets/data/class_distribution.json`.

**fig_ch3_correlation_heatmap** — [Fig. X.Y]. Pearson correlation matrix of
the 13 process parameters, computed on the training split (n=870). Annotated
cells give the correlation coefficient to two decimal places. Source:
`thesis_assets/data/correlation_matrix.csv`.

**fig_ch3_feature_ranges** — [Fig. X.Y]. Standardised (z-score) distribution
of each of the 13 process parameters over the full raw dataset (n=1451),
shown as box plots to allow direct comparison of scale and spread across
parameters measured in different physical units. Source: `data/raw/raw_data.csv`.

**fig_ch3_shap_lime_division** — Fig. 3.1. Conceptual diagram, not derived
from measured data. SHAP is used only for the quantity it estimates
reliably (which parameters); LIME is used only for the quantity it
estimates reliably (which direction). Neither method's magnitude is used as
a step size.

**fig_ch3_tier_cascade_algorithm** — Fig. 3.2. Conceptual diagram, not
derived from measured data. The full tier cascade: Tier 0 short-circuits an
already-acceptable cycle; Tier 1 attempts a sparse, SHAP-selected,
LIME-directed local move; Tier 2 falls back to a nearest-conforming-neighbour
anchor; Tier 3 escalates without issuing an adjustment. Every accepted
counterfactual is then judged once by the independent verifier, which took
no part in the search.

**fig_ch3_system_architecture** — Fig. 3.3. Structural diagram, not derived
from measured data. (a) The layered application: eight Streamlit pages over
fourteen `src/` modules over the persistence layer, with the two optional
external services (Groq, Telegram) shown dashed. (b) The root-cause-analysis
critical path for a single cycle, from raw parameters through the champion
classifier, the SHAP/LIME-guided tier cascade, and the independent MLP
verifier, with the circularity boundary marked at the point the verifier is
consulted. Source: `scripts/generate_architecture_figure.py`.

## Chapter 3 Tables

**tbl_ch3_feature_specification** — [Table X.Y]. The 13 process parameters
with their physical quantity, measurement unit, and descriptive statistics
(min, max, mean, median, standard deviation) computed on the raw, unscaled
dataset. Eight of the thirteen units could not be verified against the
source paper and are marked UNVERIFIED (see final report / `feature_specification.json`).

**tbl_ch3_class_distribution** — [Table X.Y]. Sample counts and percentages
per quality class for the full dataset and for each of the training,
validation, and test splits, including the aggregate conforming
({Acceptable, Target}) and non-conforming ({Waste, Inefficient}) counts.

**tbl_ch3_split_summary** — [Table X.Y]. Sample sizes and proportions for the
60/20/20 train/validation/test split, the random seed (42), and confirmation
that per-class proportions are preserved within 2 percentage points across
splits (stratified split).

**tbl_ch3_hyperparameter_provenance** — [Table X.Y]. Mapping of the champion
Random Forest's hyperparameters against the configuration reported in
Polenta et al. (2022), Table 5, with each deviation classified and cross-
referenced to its justification in `docs/hyperparameter_provenance.md`.

**tbl_ch3_tree_depth** — [Table X.Y]. Configured versus empirically realised
tree depth across the 151 estimators of the champion Random Forest,
demonstrating that the configured `max_depth=79` is not a binding constraint
in practice (realised maximum depth: 20).

**fig_ch3_expert_study_design** — Fig. 3.4. Schematic of the expert
evaluation sub-study design, not derived from measured data. Twelve cards
drawn as six matched confirmed/unconfirmed pairs, distributed across three
counterbalanced decks, rated blind to verifier status, followed by the
post-task explanation, trust and adoption scales and a debrief at which
verifier status is disclosed.

## Chapter 4 Figures

**fig_ch4_algorithm_comparison** — [Fig. X.Y]. Five-fold stratified
cross-validation mean accuracy (± one standard deviation) for the six
candidate algorithms evaluated on the training split, ranked by CV mean —
the model-selection criterion used in this work.

**fig_ch4_confusion_matrix_test** — [Fig. X.Y]. Confusion matrix of the
champion model on the held-out test split (n=291), annotated with raw
counts and row-normalised percentages.

**fig_ch4_per_class_vs_baseline** — [Fig. X.Y]. Per-class precision and
recall on this work's held-out test split (n=291) against the Random Forest
row of Polenta et al. (2022), Table 10. **Protocol difference:** the paper's
values are summed across the 5 folds of a stratified 5-fold cross-validation
over the full 1451-sample dataset, not a held-out split; the two are not a
like-for-like comparison and should be read as directionally indicative
only (see `docs/hyperparameter_provenance.md`, Section 5).

**fig_ch4_shap_global_bar** — [Fig. X.Y]. Global feature importance from
SHAP TreeExplainer, computed as the mean absolute SHAP value per feature
over the full training split, aggregated across all four output classes.

**fig_ch4_shap_beeswarm** — [Fig. X.Y]. SHAP summary (beeswarm) plot for the
Target class, computed on a 200-sample random draw from the training split
(seed 42). Colour encodes the underlying feature value; horizontal position
encodes the signed SHAP contribution.

**fig_ch4_shap_local_waterfall** — [Fig. X.Y]. Local SHAP explanations for
three worked test-split cases, one per outcome of interest: a correctly
classified Waste cycle (test index 8), a correctly classified Inefficient
cycle (test index 5), and a correctly classified Target cycle (test index
0). Each panel decomposes the model's predicted-class probability from the
SHAP expected value to the realised prediction, largest contributions first.

**fig_ch4_lime_local** — [Fig. X.Y]. LIME local linear coefficients for the
same three test-split cases as the SHAP waterfall figure above (test indices
8, 5, and 0), for direct SHAP/LIME comparison on identical cycles.

**fig_ch4_importance_method_comparison** — [Fig. X.Y]. Rank comparison of
the 13 process parameters across three importance methods: this work's SHAP
ranking (training split) against the Relief and ANOVA filter rankings
reported in Polenta et al. (2022), Figures 2-3. Spearman rank correlation:
r=0.659 (SHAP vs. Relief), r=0.604 (SHAP vs. ANOVA) — moderate positive
agreement, with "cycle time" ranked first by all three methods.

**fig_ch4_tier_distribution** — [Fig. X.Y]. Distribution of RCA outcomes
(Tier 1, Tier 2, Tier 3, and already-acceptable) across the five confidence
thresholds swept in the sensitivity study, test split (n=147 non-conforming
cycles per threshold).

**fig_ch4_tradeoff_resolution_validator** — [Fig. X.Y]. **Central result
figure.** Resolution rate (falling) and independent-validator agreement rate
(rising) as a function of the acceptance-confidence threshold, test split.
The default operating point (threshold = 0.55) is annotated. Raw counts are
labelled at every marker given the small samples at the tight end of the
sweep — at threshold 0.95, resolution is 7/147 and validator agreement is
6/7.

**fig_ch4_tradeoff_maxiter** — [Fig. X.Y]. The same resolution-rate /
validator-agreement trade-off as a function of the counterfactual search's
iteration budget (10, 25, 50, 150), threshold fixed at 0.55, test split.

**fig_ch4_method_comparison_metrics** — [Fig. X.Y]. Mean proximity, sparsity
(number of adjusted features), and nearest-conforming-neighbour distance for
the 3-tier RCA engine versus the centroid-ablation baseline, test split.

**fig_ch4_validator_by_split_method** — [Fig. X.Y]. Independent-validator
agreement rate for both RCA methods (3-tier, centroid-ablation) on both data
splits (validation, test), with the McNemar exact-test p-value for each
split annotated (val: p=0.625; test: p=0.180 — neither significant at
α=0.05).

**fig_ch4_top_adjusted_features** — [Fig. X.Y]. The five process parameters
most frequently selected for adjustment by the 3-tier RCA engine across all
resolved test-split cases.

**fig_ch4_psi_sensitivity** — [Fig. X.Y]. Population Stability Index (PSI)
for each of the 13 process parameters under synthetic distribution shifts of
magnitude k·σ (k ∈ {0,1,2,3}), with the moderate (PSI=0.10) and critical
(PSI=0.20) drift thresholds marked.

**fig_ch4_expert_c1c5_diverging** — Fig. 4.16. Diverging stacked bar chart of
the C1–C5 case-rating item distributions, by verifier status reconciled
against this thesis's own independent verifier (12 participants, 144 case
responses). Every item runs in favour of confirmed recommendations.
**Palette note:** this figure and `fig_ch4_expert_scale_distributions` use a
five-point red–grey–blue diverging scheme
(`#B03A2E,#D98880,#BDC3C7,#7FB3D5,#1F618D`), a deliberate departure from the
Okabe–Ito qualitative palette used elsewhere in this thesis. Okabe–Ito is
designed for unordered categorical data; these two figures encode an ordered
five-point Likert scale (Strongly Disagree → Strongly Agree), for which a
symmetric diverging scheme around a neutral midpoint is the conventional and
more legible choice. Kept as is rather than converted to Okabe–Ito.

**fig_ch4_expert_c6_behavioural** — [Fig. X.Y]. Behavioural intention (C6,
"would act on this on the shop floor") by reconciled verifier status: 70.8%
confirmed vs. 56.9% unconfirmed.

**fig_ch4_expert_scale_distributions** — [Fig. X.Y]. Diverging stacked bars
for the explanation (E1–E8), trust (T1–T7, reverse-scored), and adoption
(A1–A5) items across all twelve participants. Not affected by verifier-status
reconciliation. Uses the same diverging Likert palette as
`fig_ch4_expert_c1c5_diverging` — see the palette note there.

## Chapter 4 Tables

**tbl_ch4_algorithm_comparison** — [Table X.Y]. Five-fold CV mean/std
accuracy and single-split validation accuracy/F1 for all six candidate
algorithms, training split.

**tbl_ch4_test_performance** — [Table X.Y]. Headline test-split (n=291)
performance of the champion model: accuracy, weighted and macro F1, and
non-conformance detection precision/recall.

**tbl_ch4_per_class_metrics** — [Table X.Y]. Per-class precision, recall,
and support on the held-out test split.

**tbl_ch4_confusion_matrix** — [Table X.Y]. Full 4x4 confusion matrix on the
test split with row and column totals.

**tbl_ch4_baseline_comparison** — [Table X.Y]. This work's per-class
precision/recall (test split, n=291) against Polenta et al. (2022), Table
10, Random Forest row. Protocol difference noted in the table itself: the
paper reports samples summed across 5 CV folds over the full dataset, not a
held-out split.

**tbl_ch4_shap_global_ranking** — [Table X.Y]. All 13 process parameters
ranked by mean absolute SHAP value, aggregated across classes, training
split.

**tbl_ch4_importance_method_comparison** — [Table X.Y]. Side-by-side SHAP,
RF impurity, Relief, and ANOVA importance values for all 13 parameters
(mapped to the paper's parameter names), with Spearman rank correlations
between SHAP and each of the other three methods.

**tbl_ch4_rca_summary** — [Table X.Y]. RCA tier counts, resolution rate, and
validator agreement rate on both the validation and test splits at the
default configuration (threshold=0.55, max_iter=150).

**tbl_ch4_counterfactual_case** — [Table X.Y]. The validator-confirmed
worked counterfactual case (test index 39) flattened into a
parameter/original/suggested/delta table, in real engineering units.

**tbl_ch4_method_comparison** — [Table X.Y]. All five comparison metrics
(resolution rate, validator rate, proximity, sparsity, NN distance) for both
RCA methods on both data splits, with the corresponding McNemar p-value.

**tbl_ch4_tier_sensitivity** — [Table X.Y]. All eight sensitivity-sweep
configurations (five confidence thresholds, three additional iteration
budgets) on both the validation and test splits.

**tbl_ch4_drift_sensitivity** — [Table X.Y]. PSI value at each synthetic
shift magnitude (k=0,1,2,3) for each of the 13 process parameters.

**tbl_ch4_expert_items_by_status** — Table 4.25. Likert response distribution
for C1–C5 (median, mean, SD, full 1–5 counts) by verifier status, reconciled
against this thesis's own independent verifier rather than the card
generator's standalone reimplementation (n=72 responses per status; 12
participants × 6 cards).

---

## Chapter 5 Figures (§5.2 discussion)

**fig_ch5_unjustified_counterfactual** — Fig. 5.1. Conceptual schematic, not
derived from measured data (the 0.829 figure is the real, reported mean;
its illustration here is not to scale). A counterfactual can be valid under
the model — inside its labelled-conforming region — while sitting far from
the real conforming data manifold, which is the unjustified-counterfactual
pattern of Laugel et al.

## Chapter 5 Figures (§5.5.3 external-validity probe)

**fig_probayes_structure** — Fig. 5.2. (a) Label purity of all 47 ProBayes
design points — every point is either entirely conforming or entirely
non-conforming. (b) Nominal row count (564) against the effective sample
size at each stage of the leave-one-experiment-out probe (47 design points,
13 non-conforming, 8 with at least one champion-flagged cycle).

**fig_probayes_gap** — Fig. 5.3. Self-reported resolution against
independent verifier confirmation at the default acceptance threshold, on
the reference dataset (95.24% / 6.43%, 88.81pp gap) and on ProBayes
(100.0% / 50.0%, 50.0pp gap).

**fig_probayes_sweep** — Fig. 5.4. Threshold sweep on both datasets. (a)
Reference dataset: resolution falls, confirmation rises near-monotonically
— the tunable frontier of §4.6. (b) ProBayes: resolution falls similarly,
but the three-tier engine's confirmation-given-resolution stays within a
45.7%–59.3% band rather than rising to compensate.

**fig_probayes_design_points** — Fig. 5.5. Verifier confirmation by
held-out design point at the default threshold (5 of 8 points yield any
confirmation; Wilson 95% CI 30.6%–86.3%). Confirmed recommendations
concentrate in a minority of design points.

---

## Appendix

**figures/appendix/README.md** is a checklist, not a rendered figure — it
lists the 8 application pages that must be captured manually from a running
Streamlit session and is referenced here for completeness rather than
captioned.
