# Pre-Submission Remediation Log

Running log of the 16-task remediation pass. Per task: files touched, exact
strings changed, source artefact for any inserted number, and anything that
could not be resolved and needs the author's input.

Rules in force for this whole pass (restated from the task brief):
1. Never invent a number — every inserted value must be traceable to a named
   artefact file, cited here by path + JSON key / CSV column.
2. Do not change any computed result — corrections are to description, not
   to the pipeline. `run_all_evaluations.sh` is not executed.
3. Do not soften findings, even when a correction makes a result less
   flattering.
4. Commit per task, not one large commit.

---

## Task 1 — DOI markup repair

**Status: done.**

**Problem.** All 70 `doi:` entries in `thesis_latex/references.tex` had the
`\url{}` scope truncated at `10`, e.g.
`doi: \url{https://doi.org/10}.1080/1364557032000119616.` — the DOI suffix
sat outside the hyperlink as plain text.

**Fix.** Wrote `scripts/fix_reference_dois.py`, a regex repair
(`\url\{https://doi\.org/10\}\.([^\s]+?)\.$` → `\url{https://doi.org/10.<suffix>}.`)
run once over `thesis_latex/references.tex`. Verified before running:
- All 70 malformed entries end their line in a single trailing `.` (no
  format variants).
- 5 entries (`ref11`, `ref33`, `ref59`, `ref65`, `ref90`) contain an
  escaped `\_` in the DOI suffix (e.g. `10.1007/978-981-13-2375-1\_30`).
  Since the `url` package treats `_` literally inside `\url{}` and does not
  expect the LaTeX escape, the script un-escapes `\_` → `_` for the part
  that moves inside the brace.
- `papers_latex/paper1.tex` (21 DOIs) and `papers_latex/paper2.tex`
  (22 DOIs) use bare `doi: 10.xxxx` text with no `\url{}` wrapper at all —
  confirmed via `grep -c 'url{https://doi' papers_latex/paper*.tex` → 0.
  Not affected by this pattern; not touched.

**Result.** `grep -c 'doi.org/10}' thesis_latex/references.tex` → 0 malformed
entries remaining (was 70). `grep -c '\\url{https://doi\.org/10\.' references.tex`
→ 70 correctly-formed entries.

**Verification.** 2-pass XeLaTeX compile of `thesis_latex/main.tex`: exit 0,
no fatal (`! `) errors, no undefined-reference warning, 200 pages. One
pre-existing `Missing character: There is no → in font ectt1000!` warning
remains (ch4.tex §4.5.3, "10.00% against 6.43%" — confirmed pre-existing
from an earlier session, unrelated to this task, not fixed here as it is
out of scope for Task 1).

**Files touched:** `thesis_latex/references.tex`, `scripts/fix_reference_dois.py` (new),
`thesis_latex/main.pdf` (recompiled).

---

## Task 2 — Fill remaining data tables in ch4.tex

**Status: done** (plus two items filled beyond the task's explicit list — see note).

**Table 4.10 — SHAP–LIME rank agreement (lines 536–539).** All four rows were
placeholders, not just `spearman_r_std`/`top5_overlap_mean/std` as the task
description implied — `spearman_r_mean` was also unfilled. Source:
`thesis_assets/data/shap_lime_agreement.json`:
- `spearman_r_mean` = 0.6333
- `spearman_r_std` = 0.2047
- `top5_overlap_mean` = 4.02
- `top5_overlap_std` = 0.6224

**Table 4.11 — LIME repeatability (lines 567–568).** Source:
`thesis_assets/data/lime_stability.json`:
- `top5_overlap_with_first_run_mean` = 5.0
- max of `coefficient_std_by_feature` = 0.004470 (key: "CPn - Screw position at the end of hold pressure")

Added one sentence noting that `lime_stability.json` does not record
per-run coefficient *sign*, so Task 2's requested sign-flip check cannot be
answered from this artefact (per Rule 1: report, don't estimate). What the
artefact does establish — `top5_overlap_with_first_run` = [5,5,5,5,5,5,5,5,5,5]
and `top5_feature_frequency_across_runs` — is that the selected top-5 *set*
was identical across all 10 runs.

**Table 4.15 — top-adjusted parameters (lines 750–754).** Source:
`models/rca_evaluation_test.json` → `top_adjusted_features`:
Melt temperature 66, APVs (specific injection pressure peak) 54, SKx
(closing force) 17, Mm (torque mean) 1, Mold temperature 1.

**Checked whether Table 4.15 tracks the global SHAP ranking, as the task
asked — it does not, and the surrounding claim (previously "the distribution
is expected to track the global SHAP ranking...") has been rewritten to
report and explain what is observed instead of asserting what was
predicted.** Traced the mechanism through the source: `top_feature` in
`scripts/evaluate_rca.py` is the feature `src/counterfactual_rca.py`'s
`_build_adjustments` ranks first after sorting by \emph{real-unit} delta
magnitude, not by \textbar SHAP\textbar. Tier 1 moves all five SHAP-selected
features by an identical standardised step each iteration, so converting
back to real units multiplies that shared movement by each feature's raw
standard deviation (`thesis_assets/data/feature_specification.json`). Melt
temperature (σ=5.62) and specific injection pressure (σ=25.52) have two of
the three largest raw standard deviations of the 13 parameters, against
0.43 and 0.34 for cycle time and plasticizing time (the two parameters that
head the global SHAP ranking) — which is why they dominate Table 4.15
despite ranking eighth and unranked-in-top-5 respectively by mean
\textbar SHAP\textbar. This causal account is grounded in the code path and
the artefact's std values, not asserted as the sole explanation; local
per-cycle SHAP selection frequency (vs. the global training-split average)
is named as a second, unquantified contributing factor.

**§4.3.4 timing values.** Checked lines 592–597 (`SHAP calls timed`, `SHAP
mean time per call`, etc.) — already filled with real values, not
placeholders. No `needsdone` present in this subsection. Task description's
premise did not hold; no action needed or taken.

**Beyond the explicit task list — two more `needsdone` cells in ch4.tex
fell into the same "insert from a named artefact" pattern and were fixed
opportunistically, flagged here in case this was not wanted:**

- Line 1016 (McNemar validation-split contingency table): source
  `models/rca_comparison_val.json` → `mcnemar_test.contingency`
  (`a_both`=18, `b_greedy_only`=3, `c_rca_only`=1, `d_neither`=125).
  Cross-checked the `a_both`/`b_greedy_only`/`c_rca_only`/`d_neither` →
  table-cell mapping against the already-published test-split table (14/2/7/124)
  before trusting it for validation, and cross-checked the resulting row/column
  totals (19, 128, 21, 126) against `rca_comparison_val.json`'s independently
  reported `validator_confirmed` counts (3-tier: 16, resolved-only; Greedy: 18,
  resolved-only) plus the 3 unresolved Tier-0 cycles on this split (147 total,
  144 resolved — validation's unresolved count differs from test's 7). All
  values reconcile exactly.
- Line 1403 (PSI table, "SKs -- Clamping force peak" at k=3): source
  `thesis_assets/tables/csv/tbl_ch4_drift_sensitivity.csv`, value 6.6504.

**Verification.** 2-pass XeLaTeX compile: exit 0, no fatal errors, no
undefined references, 201 pages (was 200 after Task 1).

**Files touched:** `thesis_latex/chapters/ch4.tex`, `thesis_latex/main.pdf`.

---

## Task 3 — Hardware specs

**Status: done; OS still open (needs author input).**

Inserted into `thesis_latex/chapters/ch4.tex` §4.1.1 Table 4.1 and
`papers_latex/paper2.tex` §3.8, as supplied directly by the author (this is
first-person testimony about which machine was used, not a repo artefact
lookup, so it is not subject to Rule 1's artefact-citation requirement the
way a computed result would be):
- Processor: Intel Core i5-1135G7 (11th Gen, Tiger Lake), 4 cores / 8
  threads, base clock 2.40 GHz
- Memory: 16.0 GB (15.7 GB usable)
- Graphics: Intel Iris Xe, integrated, not used for computation
- System type: 64-bit (x64)
- Operating system: **left as `\needsdone{}` / `\TODO{}` — not supplied,
  needs the author's input.**

Added one sentence in both places clarifying that the Iris Xe unit is
listed for completeness and was not invoked for computation, so it does not
contradict the existing "no GPU acceleration was used at any stage" claim.

**Checked whether the "three to four hours" total-runtime claim
(`thesis_latex/chapters/ch3.tex`, §3.8 Orchestration) is measured or
estimated.** No artefact records a single end-to-end wall-clock time for
`scripts/run_all_evaluations.sh`; Table 4.2's per-stage timings sum to
roughly two hours from the stages that report a number, with the
data-pipeline and training stages reported only as "seconds" / "minutes"
(unspecified) and no figure at all for tree-depth verification or drift
validation. The claim was therefore an approximation, not a measured
total — added a clause saying so rather than re-labelling the number itself
(Rule 2: not re-running the pipeline to get an exact figure; Rule 1: not
inventing a precise total either).

**Verification.** Thesis: 2-pass XeLaTeX, exit 0, 201 pages, no errors.
paper2: 2-pass pdfLaTeX, exit 0, 16 pages (matches documented baseline).

**Files touched:** `thesis_latex/chapters/ch4.tex`, `thesis_latex/chapters/ch3.tex`,
`papers_latex/paper2.tex`, `thesis_latex/main.pdf`, `papers_latex/paper2.pdf`.

---

## Task 4 — "Five deviations" → "four deviations"

**Status: done.**

Source: `thesis_assets/tables/csv/tbl_ch3_hyperparameter_provenance.csv` —
3 rows `Identical` (`n_estimators`, `min_samples_leaf`, `min_samples_split`),
4 rows `Deviation` (`criterion`, `max_depth`, ensemble type, evaluation
protocol), 1 row `Equivalent` (features per split — both evaluate to 3), 1
row `Addition` (`random_state`, not specified upstream). Four is the correct
count of `Deviation`-status rows.

Tree-wide grep for `five deviation|five documented|5 deviations|five
hyperparameter deviation|five documented differences` found 10 instances
across 8 files (2 more files than the task's named list of ch1/ch5/paper2):
`thesis_latex/appendices/appB.tex:194`, `ch1.tex:80` (§1.4 Objective 2),
`ch1.tex:125` (Contribution 5), `ch3.tex:945`, `ch4.tex:356`, `ch5.tex:37`,
`ch5.tex:307` (L4), `ch6.tex:98` (C7), `papers_latex/paper2.tex:108`
(Materials and Methods) and `:226` (Results). All 10 changed "five" →
"four"; re-ran the grep afterward and it returns nothing.

Note on `paper2.tex:108`: its own prose already enumerates exactly four
things (criterion; ensemble-type substitution; the consequent
features-per-split change, described but not itself double-counted as a
fifth deviation; and `max_depth` as "a further, distinct deviation") while
the sentence introducing them said "Five" — the correction to "Four" makes
the stated count match what the paragraph actually lists, independently of
the CSV cross-check.

**Verification.** Thesis: 2-pass XeLaTeX, exit 0, 201 pages. paper2:
2-pass pdfLaTeX, exit 0, 16 pages (baseline).

**Files touched:** `thesis_latex/appendices/appB.tex`,
`thesis_latex/chapters/{ch1,ch3,ch4,ch5,ch6}.tex`,
`papers_latex/paper2.tex`, `thesis_latex/main.pdf`, `papers_latex/paper2.pdf`.
