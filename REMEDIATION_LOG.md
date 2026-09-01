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

---

## Task 5 — Correct Wilson confidence intervals

**Status: done.**

Wrote `scripts/wilson_interval.py` (uses `statsmodels.stats.proportion.proportion_confint`,
`method="wilson"`, α=0.05) computing from named artefacts, with an
assertion cross-checking the 3-tier test-split count against two
independent source files:
- 3-tier engine, test split: `models/rca_evaluation_test.json` →
  `validator_confirmed`=9, `tier_counts.tier1_resolved`=140 (cross-checked
  against `models/rca_comparison_test.json` → `"3-tier RCA"` block, same
  9/140) → **[3.42%, 11.77%]**
- Centroid ablation, test split: `models/rca_comparison_test.json` →
  `"Greedy"` block, `validator_confirmed`=14, `resolved`=140 →
  **[6.05%, 16.09%]**
- 3-tier engine, validation split: `models/rca_comparison_val.json` →
  `"3-tier RCA"` block, `validator_confirmed`=16, `resolved`=144 →
  **[6.96%, 17.29%]**

All three match the task brief's target values exactly. Applied:
- `ch5.tex` §5.2.2 ("Reading 3"): "4–12%" / "6–17%" → "3.4% to 12%" / "6% to 16%"
- `ch5.tex` §5.4 (L2): "roughly 4% to 12%" → "roughly 3.4% to 12%"
- `ch6.tex` §6.2.4 (RQ4, "On magnitude"): "roughly 4% to 12%" → "roughly
  3.4% to 12%"; also **added** the validation-split CI (16/144, [6.96%,
  17.29%]) next to the existing bare "11.11%" mention — the task specified
  this exact value with no "was X" framing, which reads as new content
  rather than a correction; the nearest natural insertion point already
  quoted the underlying 11.11% figure without a CI attached.
- `paper2.tex` (circularity finding, §Results): "roughly 4% to 12%" →
  "roughly 3.4% to 12%"
- `appendices/appG.tex` §G.3.4: rewrote the sentence describing these
  intervals to name `scripts/wilson_interval.py` and its three source
  files, replacing the previous "computed from counts already reported by
  the evaluation scripts" (true but pre-dated the script's existence) and
  adding the previously-unlisted §6.2.4 occurrence. Note: while checking
  §G.3.4's own literal section references against `main.aux`, confirmed
  "§5.2.2 and §5.4" were already the correct resolved numbers for the two
  locations it already named (`why-the-ablation-comparison-generalises-the-finding`
  → 5.2.2; `limitations` → 5.4) — no renumbering error found there.

Tree-wide grep for `4% to 12%` / `6-17%` after editing returns nothing.

**Verification.** Thesis: 2-pass XeLaTeX, exit 0, 201 pages. paper2:
2-pass pdfLaTeX, exit 0, 16 pages (baseline).

**Files touched:** `scripts/wilson_interval.py` (new),
`thesis_latex/chapters/ch5.tex`, `thesis_latex/chapters/ch6.tex`,
`thesis_latex/appendices/appG.tex`, `papers_latex/paper2.tex`,
`thesis_latex/main.pdf`, `papers_latex/paper2.pdf`.

---

## Task 6 — Correct the escape count

**Status: done.**

Verified against `models/test_evaluation.json` → `confusion_matrix`
(row/column order Waste, Acceptable, Target, Inefficient, confirmed by
matching diagonal/row-sum entries against `per_class` recall values):
row Waste = [70, 4, 0, 0]; row Inefficient = [0, 0, 4, 69]. Of 147
non-conforming test cycles (74 Waste + 73 Inefficient), 139 are correctly
flagged non-conforming (70 + 69) and **8 escape as conforming**: 4
\emph{Waste}→\emph{Acceptable} + 4 \emph{Inefficient}→\emph{Target}.
139/147 = 0.9456, matching `non_conformance_recall` exactly; 8/147 = 5.44%
is its exact complement. This matches the task brief's stated correction
precisely.

`papers_latex/paper2.tex` (Results, confusion-matrix paragraph) previously
reported only "the consequential error ... occurs in 4 of 74 \emph{Waste}
cycles", omitting the 4 \emph{Inefficient}→\emph{Target} escapes entirely.
Rewrote to state both cells and the 8/147 aggregate.

Added the same aggregate figure to `thesis_latex/chapters/ch4.tex` — the
task named §4.2.3, but the confusion-matrix/escape discussion actually
lives in **§4.2.2** (`champion-performance-on-the-held-out-test-split`,
confirmed via `main.aux`); §4.2.3 is "Per-Class Precision and Recall,"
a different subsection with no escape framing to correct. Added the
aggregate-escape paragraph where the content it corrects actually is,
immediately after the existing Waste→Acceptable/Acceptable→Waste
discussion, rather than forcing it into §4.2.3.

**Beyond the task's named locations:** `ch5.tex` §5.1 ("The four
\emph{Waste}→\emph{Acceptable} errors ... are \textbf{the escapes}")
used the definite article for only the Waste-specific subset, which reads
as exhaustive given "escape" is used elsewhere in this thesis for the full
non-conforming-classified-as-conforming population. Reworded to "the
safety-critical escapes" with a parenthetical pointing to §4.2.2's
complete count, without disturbing the paragraph's Waste/Acceptable-specific
threshold-shifting discussion, which is legitimately scoped to that one
class boundary.

Checked `ch6.tex` and `abstract_en.tex` per the task's instruction — neither
contains a narrowed Waste-only framing of the escape count (ch6.tex L27
already states the aggregate `non_conformance_recall` = 94.56% without
narrowing to one class; the abstract does not mention escapes by count at
all). No change needed in either.

**Verification.** Thesis: 2-pass XeLaTeX, exit 0, 202 pages (was 201).
paper2: 2-pass pdfLaTeX, exit 0, 16 pages (baseline).

**Files touched:** `thesis_latex/chapters/ch4.tex`, `thesis_latex/chapters/ch5.tex`,
`papers_latex/paper2.tex`, `thesis_latex/main.pdf`, `papers_latex/paper2.pdf`.

---

## Task 7 — "Four research questions" → "Five"

**Status: done.**

`ch3.tex` §3.1.2 lead-in read "Four research questions drive the design"
directly above a list of RQ1 through RQ5. Changed to "Five." Tree-wide
grep for `four research questions|four RQs` (case-insensitive) found no
other instance. Confirmed RQ5 appears correctly and consistently in
`ch1.tex` §1.3 (line 64), `ch4.tex` Table 4.26 (line 1613), and `ch6.tex`
§6.2.5 (line 63) — no changes needed there.

**Verification.** 2-pass XeLaTeX, exit 0, 202 pages (unchanged from Task 6).

**Files touched:** `thesis_latex/chapters/ch3.tex`, `thesis_latex/main.pdf`.

---

## Task 8 — Add missing "evaluation protocol" row to paper2 Table 1

**Status: done.**

Source: `thesis_latex/appendices/appB.tex` §B.4.5 (`b.4.5-evaluation-protocol`)
and its summary table row (line 76): "Evaluation protocol & 5-fold CV, full
dataset & Single held-out split & Deviation". `paper2.tex`'s Table 1
(`tab:hyper`) previously listed only 5 of the master table's 9 rows
(3 deviations + 1 equivalent + 1 identical), omitting this 4th deviation
entirely — which is why the table showed only 3 deviation rows against the
prose's (now-corrected, Task 4) claim of 4.

Rewrote the table to match the full master table in `appB.tex`: added
`Evaluation protocol` (Deviation) plus, per the task's suggestion to
consider completeness, the three previously-omitted `Identical`/`Addition`
rows (`min_samples_leaf`, `min_samples_split`, `random_state`) — the table
now has 9 rows against `appB.tex`'s 9.

Also rewrote the lead-in paragraph immediately above the table: it
previously enumerated three causes ("scikit-learn not implementing gain
ratio," the ensemble substitution, "the consequent change to the
features-per-split rule") plus `max_depth` as "a further, distinct
deviation" and summed them to "four" — but the features-per-split item is
classified `Equivalent`, not `Deviation` (both evaluate to 3 at $m=13$),
and the evaluation-protocol deviation was never named at all. Rewrote to
name all four real deviations explicitly (criterion, ensemble type,
evaluation protocol, max\_depth) and state plainly that the
features-per-split change is not counted as a fifth.

**Verification.** 2-pass pdfLaTeX, exit 0, 16 pages (baseline unchanged).
The two pre-existing overfull-hbox warnings (15.8455pt at the "Ensemble
type" row, 12.82254pt elsewhere) are unchanged in magnitude, just shifted
to later line numbers by the inserted rows — not a new regression. A few
additional `Underfull \hbox (badness 10000)` warnings appear in the now-longer
table, the same cosmetic class already present in the table before this
edit.

**Files touched:** `papers_latex/paper2.tex`, `papers_latex/paper2.pdf`.

---

## Task 9 — Supersession banners on `claude/expert_evaluation_results.md` / `findings.md`

**Status: first half not actionable (files do not exist); second half (repo-wide
stale-figure sweep) done, nothing unaddressed found.**

**Verified before acting, per the "never invent" ethos:** neither
`claude/expert_evaluation_results.md` nor `claude/expert_evaluation_findings.md`
exists anywhere in this repository. `find . -iname "*expert_eval*result*" -o
-iname "*expert_eval*finding*"` (excluding `.venv`) returns nothing under
any casing or path, and no `claude/` directory exists at all. These two
paths were flagged as unverified against the actual repo in this pass's
planning stage (see the earlier discrepancy note in this log's preamble
context) and the check confirms they don't exist — not fabricating a
banner for files that were never created. If the task's author had
specific files in mind under different actual paths, that needs
clarifying; nothing was skipped for lack of effort.

**Repo-wide stale-figure sweep, as instructed regardless:** grepped for
`3.40|3.54|68.1|59.7|-0.136|0.8438` across all `.md`/`.tex`/`.json`/`.csv`
files (excluding `.venv`, `.git`). 14 files matched; every match was
checked individually:
- `expert_evaluation_assets/FINDINGS.md` and
  `expert_evaluation_assets/expert_evaluation/FINDINGS.md` — both already
  carry the "⚠ Superseded by verifier reconciliation" banner at the top
  (confirmed by reading the first 15 lines of each).
- `expert_evaluation_assets/thesis_integration.md` and
  `expert_evaluation_assets/expert_evaluation/docs/thesis_integration.md`
  — both already carry the superseding notice naming the stale figures
  explicitly and pointing to the reconciled ones.
- `analysis/results.json`, `analysis/table_items_by_status.csv`,
  `data/cases_master.json`, `data/case_pool.json` — these are the
  legitimate pre-reconciliation data artifacts; by design they hold the
  original numbers (that is what makes them the reconciliation script's
  input). Not prose claims, no supersession marker applicable.
- `analysis/results_RECONCILED.json`,
  `analysis/table_items_by_status_RECONCILED.csv`,
  `thesis_assets/tables/csv/tbl_ch4_expert_items_by_status.csv` — checked
  these carefully since the last one is the actual artefact
  `appD.tex`/`MANIFEST.md` cite for thesis Table 4.25. All three "hits"
  are coincidental: e.g. `tbl_ch4_expert_items_by_status.csv`'s "68.1" is
  a per-item `pct_agree` value for C1-confirmed, not the old aggregate
  headline. Verified the file's actual aggregate is correct: averaging its
  five `mean` values for `confirmed` gives exactly 3.614, and for
  `unconfirmed` exactly 3.322 — the reconciled figures, computed by hand
  from the CSV to confirm.
- `docs/design_check_report.md` — its "3.44 / 3.54" table is explicitly
  labelled "n = 12 simulated" data illustrating two hypothetical design-check
  scenarios computed *before* real collection; never presented as a real
  finding, so no supersession marker is applicable.
- `data/raw/raw_data.csv`, `models/rca_comparison_test.csv`,
  `thesis_assets/data/local_explanations.json` — unrelated numeric
  coincidences (raw sensor values, unrelated statistics); not expert-eval
  results at all.

No file was found asserting the stale expert-eval headline figures as
current findings without a supersession marker.

**Files touched:** none (verification-only task; no code or content changes).

---

## Task 10 — Reconcile the provenance chains

**Status: done, with the task's premise corrected.**

**Verified before acting:** the task brief's "chain (2)" —
`data/EXPERT_EVAL_REAL_repaired.xlsx`, `scripts/15_analyze_matched.py`,
`analysis/matched_results_real.json` — does not exist anywhere in the
repository (`find` for all three names, no hits; `expert_evaluation/data/`
contains only `blank_entry_workbook.xlsx`, `case_pool.json`,
`cases_master.json`, `rca_summary.json`, `responses.xlsx`, and
`expert_evaluation/scripts/` has no `15_analyze_matched.py`, only
`15_reanalyze_reconciled.py`). There are **two** provenance chains in this
repository, not three. Wrote `Expert_Evaluation_assets/expert_evaluation/PROVENANCE.md`
describing the two real ones (original/superseded via `07_analyze.py` →
`results.json`; reconciled/cited via `14_reconcile_verifier.py` →
`15_reanalyze_reconciled.py` → `results_RECONCILED.json`) and stating this
correction explicitly rather than writing a document reconciling a chain
that isn't there.

**Cross-checked `appD.tex` and `MANIFEST.md` against the two real chains**
(full detail in `PROVENANCE.md`): every expert-eval row points to the
correct chain, including `fig_ch4_expert_scale_distributions`, which
correctly cites the non-reconciled `results.json` because that figure
(E1–E8/T1–T7/A1–A5) is genuinely unaffected by verifier-status
reconciliation. Hand-verified `thesis_assets/tables/csv/tbl_ch4_expert_items_by_status.csv`
(Table 4.25's literal source) is byte-identical to
`analysis/table_items_by_status_RECONCILED.csv` and differs from the
non-reconciled version. No incorrect chain reference found; no edit
needed to `appD.tex` or `MANIFEST.md`.

**De-duplicated the byte-identical top-level copies**, resolving the
self-contradiction flagged going into this task (an earlier session in
this same remediation effort had deliberately kept top-level and nested
copies of `FINDINGS.md`/`thesis_integration.md` in sync as a browsing
convenience; this task explicitly asks to de-duplicate instead — followed
the explicit instruction). `diff` confirmed `Expert_Evaluation_assets/FINDINGS.md`,
`README.md` and `thesis_integration.md` were each byte-identical to their
nested `expert_evaluation/` counterpart (README.md was not named in the
task but was found identically duplicated by the same check, so treated
the same way for consistency). Replaced all three top-level copies with a
one-line pointer to the nested, now-canonical file. Grepped the repo for
any reference to the top-level paths specifically (as opposed to the
nested ones) — none found, so nothing else needed updating.

**Noted directory-casing fact for the record:** git tracks this directory
as `Expert_Evaluation_assets/` (capitalised), 55 files (`git ls-files`).
Windows' case-insensitive filesystem lets `expert_evaluation_assets/`
(lowercase) resolve to the same files locally, which is why some of this
session's own commands read/wrote it under that casing without error;
`git add -A` correctly resolved everything back to the tracked capitalised
path when staging. `thesis_assets/MANIFEST.md`'s existing capitalised
references are therefore correct, not stale, contrary to what a first
glance might suggest.

**Verification.** No LaTeX changes in this task; nothing to recompile.
Confirmed via `diff` and `git status` rather than a build.

**Files touched:** `Expert_Evaluation_assets/expert_evaluation/PROVENANCE.md` (new),
`Expert_Evaluation_assets/FINDINGS.md`, `Expert_Evaluation_assets/README.md`,
`Expert_Evaluation_assets/thesis_integration.md` (all three replaced with pointers).

---

## Task 11 — Rewrite `thesis_latex/README.md`'s placeholder section

**Status: done.**

The previous "Known placeholders still in the text" section pre-dated §4.8
being written and incorrectly called it "currently a full placeholder
section" — stale since the expert-evaluation integration several tasks ago
in this remediation effort.

Regenerated from `grep -rn 'needsdone|\[Insert|TODO' thesis_latex/`
(excluding `README.md` itself and the auto-generated `main.aux`).
Rewrote the section into four categories rather than a flat list: needs
the author's personal input (titlepage, acknowledgements, appC.tex ×2,
ch4.tex OS field, appG.tex AI-tool date ranges ×4, appG.tex Arabic-reviewer
names ×3); needs a citable source rather than a personal fact (ch1.tex §1.1
GDP statistic); needs a live Streamlit screenshot (appF.tex ×7); and
standing process reminders that are not fill-in-blanks and were left in
place deliberately (appG.tex §G.1 and §G.4 meta-instructions, and appA.tex
Table A.2's inferred-not-verified caveat, which reads as permanent hedging
language rather than a value to fill in).

**Known staleness risk flagged rather than silently left:** Task 14 (later
in this list) fills the titlepage supervisor name and drafts
acknowledgements, which will make part of this list stale again
immediately after. Rather than pre-empting that here, Task 14's own commit
should also touch this section if it changes what's actually still open —
noted here as a forward pointer so it isn't missed.

**Verification.** Documentation-only change; no LaTeX content touched
(the placeholders themselves are untouched, only the README's description
of them), so no recompile is needed. Spot-checked the regenerated list
against the raw grep output line by line before writing it.

**Files touched:** `thesis_latex/README.md`.

---

## Task 13 — Appendix D table-number fix and audit

**Status: done, task's stated premise did not hold; found and fixed a
different real error in the same audit.**

**Checked the task's specific claim first.** `appD.tex`'s Chapter 4
figures/tables tables (`tab:d-3`, `tab:d-4`) are both headed with a column
literally titled **"Section"** (confirmed by reading the table headers),
and every single row in both tables — 21 figure rows, 13 table rows — gives
a section number, never a figure/table number. `tbl_ch4_expert_items_by_status`'s
"4.8.4" is therefore consistent with the column's own definition and with
every other row, not an error. Independently verified §4.8.4 actually is
"Case Ratings — the Central Result" via `main.aux`
(`\newlabel{sec:case-ratings-central}{{4.8.4}...}`), which is indeed the
subsection where both this table and `fig_ch4_expert_c1c5_diverging` are
placed in `ch4.tex`. No change made to this row — changing it as instructed
would have introduced an inconsistency into a currently-correct table.

**Audited the rest of Appendix D's stated section numbers against `main.aux`
anyway, since the task asked for the audit regardless of the specific claim's
validity.** Wrote a script parsing `ch4.tex` for every `\includegraphics{figures/ch4/*.pdf}`
and every `\label{tab:4-N}`, recording the nearest preceding `\hypertarget`,
then cross-referencing each hypertarget's resolved section number in
`main.aux`. Checked all 21 figure rows and all 13 table rows in `tab:d-3`/`tab:d-4`
plus the three §4.8 expert-eval rows individually (their hypertarget
names don't match cleanly via the automated script, so verified by hand:
§4.8.4 case ratings, §4.8.5 "Behavioural Intention (C6)", §4.8.7
"Explanation, Trust, and Adoption" — all three match `appD.tex` exactly).

**Found one genuine error:** `fig_ch4_method_comparison_metrics` was
listed at **§4.5.5**, but the actual `\includegraphics` call for this
figure (`ch4.tex` line 978) sits between the `comparison-against-the-centroid-ablation`
hypertarget (line 913) and the next hypertarget `statistical-significance`
(line 998) — i.e. inside **§4.5.3** ("Comparison Against the Centroid
Ablation"), the same section as the correctly-numbered
`fig_ch4_validator_by_split_method` row directly below it. §4.5.5 ("Where
Each Method Wins") is a real section but is not where this figure is
placed. Corrected `4.5.5` → `4.5.3`.

`tbl_ch4_tier_sensitivity`'s row states section "4.6" (the parent section,
not a subsection like "4.6.1") — checked this deliberately since it looked
unusual: this single MANIFEST row legitimately covers content from both
§4.6.1 (`tab:4-21`/`tab:4-22`, the five-threshold sweep) and §4.6.2
(`tab:4-23`, the iteration-budget sweep), matching its own description
"All eight sweep configurations" (5 + 3) and `CAPTIONS.md`'s identical
framing — citing the shared parent section is correct here, not an
oversight.

No other mismatches found across the 34 audited rows.

**Verification.** 2-pass XeLaTeX, exit 0, 202 pages (unchanged).

**Files touched:** `thesis_latex/appendices/appD.tex`, `thesis_latex/main.pdf`.

---

## Task 12 — PDF variants of the expert-eval figures

**Status: done. Confirmed with the user before running any script that
regenerates artefacts (Rule 2), per this task's own explicit instruction —
user approved proceeding.**

**Corrected which scripts actually produce the three figures before
touching anything**, since the task named only `15_reanalyze_reconciled.py`
and `07_analyze.py`: matched each thesis PNG in `thesis_assets/figures/ch4/`
against the expert-eval package's raw output by exact byte size, since
filenames differ between the two locations. `fig_ch4_expert_c1c5_diverging.png`
(68666 bytes) matches `figures/fig_c1c5_diverging_RECONCILED.png`, produced
by **`scripts/16_fig_table_425_reconciled.py`** — not one of the two named
scripts. `fig_ch4_expert_c6_behavioural.png` (47138 bytes) matches
`fig1_c6_by_verifier_status_RECONCILED.png` from `15_reanalyze_reconciled.py`.
`fig_ch4_expert_scale_distributions.png` (59597 bytes) matches
`fig4_scale_distributions.png` from `07_analyze.py`. Modified all three
scripts (`16`, `15`, `07`), not just the two named.

**Palette check, as the task asked before changing anything:** the diverging
five-point scheme (`#B03A2E,#D98880,#BDC3C7,#7FB3D5,#1F618D`) used by
`fig_ch4_expert_c1c5_diverging` and `fig_ch4_expert_scale_distributions` is
kept, not converted to Okabe–Ito — it is a red–grey–blue diverging scheme
appropriate to an ordered five-point Likert scale, and Okabe–Ito is a
qualitative palette for unordered categories. Documented as a deliberate
deviation in `thesis_assets/CAPTIONS.md`.

**Changes:** added `matplotlib.rcParams["pdf.fonttype"] = 42` (matching
`scripts/generate_thesis_figures.py`'s house style) and a companion
`fig.savefig(..., bbox_inches="tight")` PDF call alongside each script's
existing PNG save, touching only the one `savefig` call per script that
produces a thesis-cited figure (not every `savefig` in these files — `07_analyze.py`
and `15_reanalyze_reconciled.py` each produce other, non-thesis-cited
figures left untouched).

**Re-ran all three scripts** (`07_analyze.py data/responses.xlsx real`,
`15_reanalyze_reconciled.py`, `16_fig_table_425_reconciled.py`, in that
dependency order since 16 reads 15's output). **Verified no computed result
changed, per Rule 2**, by backing up `analysis/` and `figures/` before
running and diffing after: `results.json`, `results_RECONCILED.json` and
all four `_RECONCILED` CSVs compare structurally equal (Python dict
equality / `DataFrame.equals()`) to the pre-run versions; the console
output reproduced the exact known headline figures (3.4/3.536 confirmed/
unconfirmed pre-reconciliation, 3.614/3.322 reconciled, C6 59.7%/68.1% and
70.8%/56.9%) byte-for-byte matching what's already cited in the thesis.
Two of the three regenerated PNGs are byte-identical to before; the third
(`fig4_scale_distributions.png`) differs at ~1.6% of pixels with a low mean
absolute difference (1.14/255) and no accompanying data change — consistent
with matplotlib text-antialiasing/font-hinting run-to-run jitter, not a
content change. Several other CSV/JSON files under `analysis/` showed as
git-modified after the run despite comparing content-identical in Python;
traced to line-ending normalisation (`git add` produced no actual diff for
these once staged, confirming it was cosmetic).

Copied all three new PDFs into `thesis_assets/figures/ch4/` and
`thesis_latex/figures/ch4/` (mirroring how the PNGs already existed in
both locations) and switched `ch4.tex`'s three `\includegraphics` calls
from `.png` to `.pdf`.

**Verification.** 2-pass XeLaTeX, exit 0, 202 pages (unchanged from Task 13).

**Files touched:** `Expert_Evaluation_assets/expert_evaluation/scripts/{07_analyze,15_reanalyze_reconciled,16_fig_table_425_reconciled}.py`,
regenerated figures under `Expert_Evaluation_assets/expert_evaluation/figures/`
(3 new PDFs, PNGs re-saved with only rendering-jitter differences),
`thesis_assets/figures/ch4/*.pdf` (3 new), `thesis_latex/figures/ch4/*.pdf`
(3 new), `thesis_assets/CAPTIONS.md`, `thesis_latex/chapters/ch4.tex`,
`thesis_latex/main.pdf`.

---

## Task 14 — Front matter and Appendix G placeholders

**Status: mostly done; several items deliberately left open per the task's
own instruction not to invent them.**

**`frontmatter/titlepage.tex`:** filled Supervisor (Dr. Hussain Amro),
added a new Co-Supervisor field (Dr. Ahmad Qudaimat) — no such field
existed before. Submission month/year left as `\needsdone{}`: not supplied
by the task, and Rule 1's ethos extends to not guessing a date the author
hasn't given.

**`frontmatter/acknowledgements.tex`:** drafted in full — both supervisors
by name; the Intelligent Systems Master Program faculty at PPU; the twelve
expert-evaluation participants, described by role and recruitment context
(Hebron plastic-injection-molding sector) but **not named individually**,
checked against `docs/protocol.md` line 392 first: *"Neither the
participant's name nor their employer appears in the thesis, in any
figure, or in any quoted free-text answer"* — naming them would have
violated a confidentiality commitment actually made to real participants,
so this was verified before drafting, not assumed; Polenta et al. and
iGuzzini Illuminazione for the public dataset release. Ends with
`\needsdone{}` for the author to add family/colleagues if desired.

**Beyond the task's explicit scope:** also filled the supervisor-name field
in `appendices/appC.tex`'s consent-form reproduction (line 32), now that
the name was available, for consistency with `titlepage.tex` — the same
fact was needed in two places. Left the consent form's researcher e-mail
field open (still not supplied). Updated `thesis_latex/README.md`'s
placeholder list to reflect both changes, per the forward pointer left in
Task 11's log entry.

**Left open, as instructed — not invented:**
- `appendices/appG.tex` AI-tool usage date ranges (Claude, Claude Code, Groq)
- `appendices/appG.tex` Arabic abstract reviewer name/role and Appendix C
  Arabic-column reviewer name/role
- `appendices/appC.tex` researcher contact e-mail
- `frontmatter/titlepage.tex` submission month/year

**Verification.** 2-pass XeLaTeX, exit 0, 202 pages (unchanged).

**Files touched:** `thesis_latex/frontmatter/titlepage.tex`,
`thesis_latex/frontmatter/acknowledgements.tex`,
`thesis_latex/appendices/appC.tex`, `thesis_latex/README.md`,
`thesis_latex/main.pdf`.

---

## Task 15 — Paper manuscript placeholders

**Status: done for what can be filled without the supervisors' input;
several items left as `\TODO{}` exactly as instructed.**

**Author line, both papers:** "Obadah AlQawasema, Hussain Amro and Ahmad
Qudaimat", plain names with MDPI-style superscript affiliation markers, all
three currently pointing to the same single affiliation (Intelligent
Systems Master Program, PPU). Added a `\TODO{}` immediately after asking to
confirm the affiliation is actually identical for all three and to split
it into separate superscripted lines if not — this was flagged in the task
brief itself as needing a mark if the supervisors' departments differ, and
I have no way to verify that.

**Correspondence email:** left as `\TODO{email}` in both — not supplied.

**CRediT statement, both papers:** drafted a plausible split
(Conceptualization: all three; Methodology/Software/Investigation/Writing —
Original Draft: O.A.; Writing — Review and Editing: H.A., A.Q.;
Supervision: H.A., A.Q.), marked `\TODO{Confirm with supervisors before
submission.}` immediately after — this is a proposal, not a verified
account of who actually did what, per the task's own instruction to mark
it for confirmation.

**Funding statement:** left as `\TODO{funding statement}` in both — no
funding information was supplied anywhere in this conversation to draw on.

**Use of Generative AI, both papers:** drafted from `appendices/appG.tex`
§G.1's Summary Statement — same substance (tools used substantially
throughout; research questions/design/results/conclusions are the authors'
own; all AI-assisted material reviewed and the authors take full
responsibility), condensed to paper length and pointing to Appendix G for
the full declaration, checked against the task's instruction that it "must
not be weaker than" the thesis's own declaration — it states the same
scope and the same authorial-responsibility claim, only shorter.

**Hardware specs in paper2 §3.8:** already inserted in Task 3; verified
still present, not duplicated by this task.

**Left open exactly as instructed — not invented:**
- Data Availability Statement's "tag a release and cite the commit hash"
  note (paper2 only; paper1 has no new data)
- The `alqawasema2026a` bibitem's DOI (paper2's bibliography)

**Verification.** paper1: 2-pass pdfLaTeX, exit 0, 11 pages (baseline).
paper2: 2-pass pdfLaTeX, exit 0, 16 pages (baseline).

**Regression caught and fixed during the final verification pass (after
all 16 tasks):** the long `\TODO{Confirm affiliation is identical...}`
sentence, placed as a bare centered line inside the `\author{}` block in
both papers, produced a 246.8pt overfull hbox in both PDFs — far larger
than the two documented cosmetic overfull warnings, and not present before
this task's edit. Moved it into a `\thanks{}` footnote attached to the
third author instead of a bare centered line, matching how the
correspondence-email TODO was already handled; footnote text wraps
normally and isn't constrained by the centred title-block width. Re-verified:
paper1 now compiles with **zero** overfull/underfull warnings (cleaner
than its documented baseline); paper2 shows exactly the same warnings as
immediately after Task 8 (the two pre-existing cosmetic overfull boxes,
unchanged in magnitude, plus the underfull noise from Task 8's added table
rows) — the regression is gone and nothing else changed.

**Files touched:** `papers_latex/paper1.tex`, `papers_latex/paper2.tex`,
`papers_latex/paper1.pdf`, `papers_latex/paper2.pdf`.

---

## Post-Task-15 regression fix

See the addendum inside the Task 15 section above — a real 246.8pt overfull
hbox introduced by that task's own author-block edit, caught during the
final verification pass below and fixed in a separate commit
(`fix(papers): 15 fix 246pt overfull hbox regression in author block`).

---

## Task 16 — Surface the expert sub-study in the abstract and contributions

**Status: done.**

**`frontmatter/abstract_en.tex`:** inserted two sentences between the
centroid-ablation sentence and the sensitivity-analysis sentence, exactly
where the task specified. Every figure sourced from
`Expert_Evaluation_assets/expert_evaluation/analysis/results_RECONCILED.json`:
mean C1–C5 3.614 confirmed / 3.322 unconfirmed; C6 "would act" 70.8\% /
56.9\%. "57% of uncorroborated recommendations were still accepted for
action" is 56.9% rounded, as the task's own wording implied.

**Not done, flagged rather than silently skipped:** `abstract_ar.pdf`
(the Arabic abstract, built from the standalone
`frontmatter/abstract_ar_source.tex`) is now out of sync with the English
one — it does not mention the expert sub-study. Not touched in this task:
an earlier session in this same remediation effort documented specific
`\LR{}`-vs-`\textenglish{}` bidi rendering fragility in that standalone
document, and editing it was out of this task's explicit scope. Flagging
for the author's attention rather than risking it unprompted.

**`chapters/ch1.tex`:** added **Contribution 6**, following the existing
Contributions 1–5 numbering and prose style, covering the expert-eval
result and explicitly framing the verifier-reconciliation procedure itself
as part of the contribution (independent-verification discipline applied
reflexively to the thesis's own sub-study), per the task's instruction.

**`chapters/ch6.tex` §6.3 (Contributions Revisited):** this section uses
its own **C1–C7** lettering, which is not a 1:1 mapping to ch1.tex's
Contributions 1–5 (e.g. its C4 and ch1's Contribution 4 cover different
material) — added **C8** following the existing C1–C7 pattern (including
its own "Not claimed" qualifier, matching every other C-item's format)
rather than trying to force a renumbering to match ch1's new Contribution 6
one-for-one.

**§6.2's RQ4 answer, "What the answer does not establish":** checked first
— this paragraph did not mention the expert result at all. Added one
sentence stating the 56.9% figure and its implication (a human population
showed no protective discrimination against the recommendations this
section's own numbers say should not be trusted unexamined), keeping the
paragraph's existing epistemic-limits framing rather than turning it into
a restatement of §4.8's findings.

**Verification.** 2-pass XeLaTeX, exit 0, 204 pages (was 202; growth
expected from the added abstract sentences, Contribution 6, and C8).

**Files touched:** `thesis_latex/frontmatter/abstract_en.tex`,
`thesis_latex/chapters/ch1.tex`, `thesis_latex/chapters/ch6.tex`,
`thesis_latex/main.pdf`.

---

## Final Verification Pass

Run after all 16 tasks, per the brief's own checklist.

**Remaining placeholders, logged with a reason.** Fresh
`grep -rn 'needsdone|\[Insert|TODO' thesis_latex/` (excluding `README.md`
and `main.aux`) and the equivalent `\TODO{` sweep of `papers_latex/*.tex`:
every remaining hit was logged with its reason under whichever task
touched that file (Task 3: OS field; Task 11: the full categorized sweep;
Task 14: titlepage/acknowledgements/appC; Task 15: paper author/CRediT/
funding/DOI fields) — none are unaccounted for.

**DOI regex.** `grep -c 'doi\.org/10}' thesis_latex/references.tex` → **0**.

**Thesis compile.** 2-pass XeLaTeX, exit 0, no fatal errors, no undefined
references, **204 pages** (was 200 pre-Task-1, per Task 1's log; growth
across the pass is accounted for in each task's own page-count note). One
pre-existing `Missing character: There is no → in font ectt1000!` warning
remains (ch4.tex §4.5.3), confirmed pre-existing before this remediation
pass began and out of scope for any of the 16 tasks. Updated
`thesis_latex/README.md`'s stale "184 pages" reference-copy note to 204,
with a pointer to this log.

**Papers compile.** paper1: 2-pass pdfLaTeX, exit 0, **11 pages, zero
overfull/underfull warnings** (cleaner than the documented baseline, after
the author-block regression fix above). paper2: 2-pass pdfLaTeX, exit 0,
**16 pages**, the two documented cosmetic overfull-hbox warnings unchanged
in magnitude (15.8455pt, 12.82254pt) plus the underfull noise Task 8's
added table rows introduced (cosmetic, logged there) and the one
pre-existing underfull bibliography line.

**Headline-figure consistency.** Grepped all sixteen figures named in the
brief (93.81, 94.59, 94.56, 95.24, 6.43, 88.81, 10.00, 0.180, 4.76, 85.71,
0.659, 0.604, 3.614, 3.322, 70.8, 56.9) across `thesis_latex/` and
`papers_latex/` — all sixteen present in multiple files, none at zero.
Checked every "N percentage points" mention tree-wide for a stray variant
of the 88.81-point circularity gap (e.g. "89", "88.8") — only one distinct
value (88.81) appears anywhere as a percentage-point gap; the other three
values found (0.36, 0.90, 1.23) are unrelated accuracy-comparison figures,
not variants of the same quantity.

**Test suite.** `pytest -m "unit or integration"` — **130 passed**, 0
failed. No `src/` file was touched by any of the 16 tasks, so this
primarily confirms the environment and existing code are intact, per Rule
2's "do not change any computed result."

**Files touched:** `thesis_latex/README.md`, `thesis_latex/main.pdf`.

---

# Repair Pass

Second pass, run against the task brief's own 18-task numbering. Same
rules as before (never invent a number; do not change any computed
result; do not soften findings; commit per task), plus: if a task's
premise does not hold, say so and make no change.

---

## Task 1 — Correct the per-pair direction sentence in §4.8.4

**Status: done.**

**Verified before editing.** `Expert_Evaluation_assets/expert_evaluation/analysis/table_matched_pairs_RECONCILED.csv`
gives `difference` (= `mean_c_confirmed - mean_c_unconfirmed`) as pair 3:
`0.267`, pair 4: `-0.033`, pair 5: `1.033`, pair 6: `-0.133` — matching
the brief's quoted values exactly and `results_RECONCILED.json`'s
`per_pair` data. Positive is therefore the expected direction (confirmed
rated higher), so pairs 4 and 6 run against it and pair 5 is the largest
correctly-directed pair, not a divergence — confirming the brief's
diagnosis that the existing sentence was self-contradictory
("diverges sharply **and** in the expected direction").

**Fix.** Replaced the sentence in `ch4.tex` §4.8.4 with the brief's
proposed wording verbatim (two pairs run as expected, +0.267/+1.033; two
run marginally against it, −0.033/−0.133, both under a sixth of a Likert
point; pair 5's reversed role under reconciliation is the reason it now
reads as the clearest correctly-directed pair rather than an anomaly).
Left the following sentence about the Wilcoxon not being computed at four
pairs unchanged, as instructed.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 225 pages (unchanged — text-only substitution).

**Files touched:** `thesis_latex/chapters/ch4.tex`, `thesis_latex/main.pdf`.

---

## Task 2 — Bring §6.2.4 into line with the reconciled expert result

**Status: done.**

**Problem confirmed.** `ch6.tex` §6.2.4 ("What the answer does not
establish") stated the pre-reconciliation framing ("would act on 56.9% of
the unconfirmed recommendations... essentially no protective
discrimination"), contradicting §4.8.5's and §5.2.3's own reconciled
finding of partial discrimination (70.8% vs 56.9%).

**Grep check requested by the task, run before editing.** Searched
`ch6.tex` for `56.9`, `no protective`, `did not distinguish`,
`indistinguishable`, `68.1`:
- Line 60 (§6.2.4): the sentence fixed below.
- Line 82 (C2): "statistically indistinguishable confirmation rate" —
  this is the McNemar ablation result (RQ4b), an unrelated quantity; not
  a collision with the expert-study characterisation, not changed.
- Line 100 (C8): already states "70.8% ... against 56.9% ... more than
  half ... were still accepted for action" — already matches §4.8.5's
  reconciled framing. Not changed.
- `68.1` — zero hits in `ch6.tex`.

**Fix.** Replaced the clause after the em-dash in §6.2.4 with the brief's
proposed wording verbatim, stating the 70.8%/56.9% split and the 57%
acceptance-of-uncorroborated figure, framed as partial rather than absent
discrimination.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 225 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch6.tex`, `thesis_latex/main.pdf`.

---

## Task 3 — Correct the Inefficient class count in §5.5.2

**Status: done** (plus one item found beyond the task's named file).

**Problem confirmed.** `ch5.tex` §5.5.2 stated `360 \emph{Inefficient}`,
Polenta et al.'s own published (and, per §3.2.4's footnote, erroneous)
transcription, summing to 1,446 rather than 1,451.

**Fix.** `360` → `365` in `ch5.tex` §5.5.2, sourced from
`thesis_assets/data/class_distribution.json` →
`full_dataset.by_class.Inefficient.count` (= 365, confirmed again for
this task).

**Broader sweep, as requested.** `grep -rn "360"` adjacent to
`Inefficient` across `thesis_latex/` and `papers_latex/` found one
further hit beyond the named file: `ch2.tex` §2.3.2 (the Polenta et al.
benchmark description), which stated the same "370/406/310/360" dataset
description with no attribution qualifier distinguishing it as the
source paper's own count. Since this describes the identical 1,451-sample
dataset as `ch3.tex` and `ch5.tex`, leaving it at 360 would have restated
the same contradiction one section earlier than where the fix brief was
scoped — corrected to 365 with a short pointer to §3.2.4 rather than
duplicating the full footnote. `1,446` / `1446` — zero hits anywhere in
either tree.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 225 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch5.tex`,
`thesis_latex/chapters/ch2.tex`, `thesis_latex/main.pdf`.

---

## Task 4 — Correct the inference drawn from the ProBayes ablation result

**Status: done.**

**Problem confirmed.** The paragraph's own preceding sentences state that
the centroid ablation confirms more often than the three-tier engine at
every ProBayes threshold and that McNemar reaches significance at four of
five thresholds — then the closing sentence claimed this "strengthens...
the claim... that the gap is... not of the particular search strategy,"
directly contradicting the just-stated significant difference between the
two strategies on this dataset.

**Fix.** Replaced the closing sentence with the brief's proposed text
verbatim: the probe strengthens the narrower claim (the gap is not
attributable to the explanation components, since removing them doesn't
repair it and the ablation still confirms more often), and explicitly
does \emph{not} strengthen the further claim that the two strategies are
indistinguishable, since on ProBayes they are distinguishable at 4/5
thresholds with the explanation-guided search the weaker one. §5.2.2
itself left unchanged, as instructed.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 225 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch5.tex`, `thesis_latex/main.pdf`.

---

## Task 5 — Resolve the unit-of-inference contradiction in the ProBayes sweep table

**Status: done — option (a), the column kept and requalified.**

**Problem confirmed.** `tab:probayes-sweep` reported a "McNemar $p$"
column computed over the 96 flagged cycles, while the paragraph
immediately below ("What this probe cannot support") states the 96 are
twelve near-identical replicates of 8 design points and that the design
point, not the cycle, is the independent unit — an unqualified
contradiction on the same page.

**Fix.** Chose option (a): retitled the column `McNemar $p$
(cycle-level)` and added the brief's proposed caveat sentence to the
table caption verbatim. Also added the same qualifier at the point the
$p$-values are first quoted in prose ("What reproduced," four
paragraphs above the table), since the task required the qualifier at
the point of quotation and not only in the caption — that paragraph now
states the significance is "at the cycle level" and points forward to
the table's own caveat, rather than presenting the four-of-five
significant result unqualified before the reader ever reaches the
caveat.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 overfull \verb|\hbox| warnings (checked specifically —
the widened column header did not push the table's rule width),
225 pages (unchanged). Visually confirmed the table (page 138, printed)
renders within margins with the retitled column and expanded caption.

**Files touched:** `thesis_latex/chapters/ch5.tex`, `thesis_latex/main.pdf`.

---

## Task 6 — Correct the F5 overclaim in §6.4

**Status: done.**

**Problem confirmed.** F5 claimed the probe evidences that "the direction
and approximate magnitude" of the gap are not reference-dataset-specific.
§5.5.3 explicitly limits itself to direction, at roughly half the
magnitude (50.0pp vs. 88.81pp) — Chapter 6 claimed more than Chapter 5
delivers.

**Fix.** Deleted `and approximate magnitude`, leaving the rest of F5
(including "one probe is not replication") intact.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 225 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch6.tex`, `thesis_latex/main.pdf`.

---

## Task 7 — Return the stranded External Validity paragraph to §5.5.2

**Status: done**, with one adjustment to the brief's literal placement
instruction — see below.

**Problem confirmed.** The "deployment context is characterised from thin
evidence" paragraph sat after `\label{fig:probayes-design-points}` and
immediately before `\subsection{Construct Validity}`, reading as the
probe's closing paragraph rather than an External Validity threat.

**Fix, and the adjustment.** Moved the paragraph, unreworded, into
§5.5.2. The brief said "immediately before the... subsection begins";
placing it last, however, would have made it the new antecedent of
§5.5.3's own opening sentence ("The preceding paragraph states that
establishing the generality of the self-validation gap would require
replication... That remains true"), which is unambiguously restating the
\emph{generalisation} paragraph, not the deployment-context one. Moving
the deployment-context paragraph to the literal last position would have
silently redirected that cross-reference to the wrong paragraph — the
same class of stranding bug this task exists to fix, just relocated one
paragraph earlier. Placed it third of four instead, immediately before
the generalisation paragraph, which keeps it inside §5.5.2 (not read as
part of the probe) while leaving the generalisation paragraph as the
subsection's last, preserving §5.5.3's cross-reference.

**§5.5.2 / start of §5.5.3 paragraph order, confirmed after the move:**
1. "Single-context generalisation is not established." (unchanged)
2. "The class balance is not representative of production." (unchanged)
3. "The deployment context is characterised from thin evidence." (moved here)
4. "The counterfactual finding may or may not generalise." (unchanged position: last)
5. §5.5.3 begins: "The preceding paragraph states..." (now correctly
   refers to paragraph 4).

No other §5.5.2 paragraph was found stranded elsewhere in the chapter.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 226 pages (was 225; a one-page increase from pure paragraph
relocation, consistent with reflow around the moved text — confirmed via
`grep -c` that each affected paragraph appears exactly once, no
duplication or loss).

**Files touched:** `thesis_latex/chapters/ch5.tex`, `thesis_latex/main.pdf`.

---

## Task 8 — Full sweep of hard-coded §5.5.x cross-references

**Status: done.**

**Resolved numbering, from `main.aux` `\newlabel` entries (not by eye):**
- §5.5 = Threats to Validity
- §5.5.1 = Internal Validity
- §5.5.2 = External Validity
- §5.5.3 = A Bounded Probe on a Second Process
- §5.5.4 = Construct Validity
- §5.5.5 = Conclusion Validity

**Sweep of `thesis_latex/` for `5\.5\.[0-9]`, five hits, checked against
the list above:**
- `appendices/appE.tex` "recorded as a construct-validity limitation in
  §5.5.3" --- **wrong**, Construct Validity is §5.5.4. This is the
  mismatch the task named.
- `chapters/ch1.tex` §1.5: "§5.5.3 reports one bounded probe" --- correct
  (the probe is 5.5.3). Unchanged.
- `chapters/ch5.tex` L1: "§5.5.3 reports one bounded probe" --- correct.
  Unchanged.
- `chapters/ch5.tex` §5.5.2 opening paragraph: "§5.5.3 reports one
  bounded exception" --- correct. Unchanged.
- `chapters/ch6.tex` F6: "a line running in control is not (§5.5.2)"
  (referring to the class-balance-not-representative paragraph, which is
  in External Validity) --- correct. Unchanged.

**Fix.** `appE.tex`'s reference had an existing `\label{construct-validity}`
available (confirmed in `main.aux`), so rather than hard-coding the
corrected number, converted it to `§\ref{construct-validity}` --- the
durable fix, since a label target already existed. Confirmed post-compile
via `pdftotext` that it renders as `§5.5.4`. The other four correct hits
were left as hard-coded text rather than converted, since they are not
broken and converting things that are not wrong is out of this task's
scope.

**Also checked, as instructed:** `thesis_assets/MANIFEST.md` and
`thesis_assets/CAPTIONS.md` already consistently label the probe
`§5.5.3` throughout --- no change needed. `appendices/appD.tex` §D.8,
however, labelled it `§5.5` in its section title and two table captions
(`tab:d-5`, `tab:d-6`) while the rest of the document uses `§5.5.3` for
the same probe --- corrected all three to `§5.5.3` for consistency (not
wrong, exactly, since the probe is inside §5.5, but inconsistent with
every other citation of the same material, which is what the task asked
to be reconciled).

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 226 pages (unchanged).

**Files touched:** `thesis_latex/appendices/appE.tex`,
`thesis_latex/appendices/appD.tex`, `thesis_latex/main.pdf`.

---

## Task 9 — Reconcile the seven Tier-0 short-circuits against the eight escapes

**Status: done — the subset relationship holds, verified exactly.**

**Verification performed before writing anything.** Loaded
`models/rca_results_test.csv` (columns include `sample_idx`,
`true_class`, `pred_class`, `tier`, `input_conf`, `status`). Filtered to
rows where `true_class` is non-conforming (\{0,3\} = Waste/Inefficient)
and `pred_class` (argmax) is conforming (\{1,2\} = Acceptable/Target) ---
the definition of a confusion-matrix escape. This returned **exactly
eight rows**, matching §4.2.2's reported count precisely. Of those eight,
**seven have `tier=0`** (status `already_acceptable`) and are exactly the
seven rows already discussed in §4.4.1. The eighth is test index **282**
(true \emph{Waste}, argmax \emph{Acceptable}, `tier=1`, `input_conf =
0.5295`, `status = resolved`) --- its argmax is conforming but its summed
conforming probability (0.5295) sits just below the 0.55 acceptance
threshold, so the Tier-0 short-circuit does not fire and Tier 1 attempts
(and succeeds at) a correction on it. The subset relationship the brief
hypothesised holds exactly, down to the specific sample and the specific
mechanism (argmax vs. the summed-probability criterion of §3.6.1
disagreeing about this one cycle).

**Fix.** Added two sentences to §4.4.1 stating the verified relationship:
the seven are a subset of the eight; the eighth cycle (index 282) is
named along with its confidence value and why Tier 0 did not catch it;
and the closing sentence states explicitly that both the confusion-matrix
reading (escape) and the RCA reading (attempted-and-resolved) are correct
simultaneously because they apply different decision rules (argmax vs.
≥0.55 summed probability) to the same prediction.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 226 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch4.tex`, `thesis_latex/main.pdf`.

---

## Task 10 — Verify the McNemar contingency cell mapping on both splits

**Status: done — both tables verified correct, no change made.**

**Verification performed.** Extracted the contingency cells directly from
`models/rca_comparison_test.json` and `models/rca_comparison_val.json`
(`mcnemar_test.contingency`):
- Test: `a_both=14`, `b_greedy_only=7` (ablation-only), `c_rca_only=2`
  (3-tier-only), `d_neither=124`.
- Val: `a_both=18`, `b_greedy_only=3`, `c_rca_only=1`, `d_neither=125`.

Checked against the typeset tables in `ch4.tex` §4.5.4
(`tab:4-19`, `tab:4-19b`):
- **Test table** (`tab:4-19`): "3-tier confirmed / Ablation confirmed"
  cell = 14 (= `a_both`); "3-tier confirmed / Ablation not confirmed" =
  2 (= `c_rca_only`, the 3-tier-only cell, in the correct position);
  "3-tier not confirmed / Ablation confirmed" = 7 (= `b_greedy_only`, the
  ablation-only cell, in the correct position); "neither" = 124 (=
  `d_neither`). Row/column totals (16, 131, 21, 126, 147) all reconcile.
  **Correct, matches the brief's own derived values exactly (3-tier-only
  = 2, ablation-only = 7).**
- **Validation table** (`tab:4-19b`): same cross-check, cells
  (18, 1, 3, 125) match `a_both`/`c_rca_only`/`b_greedy_only`/`d_neither`
  respectively, in the correct positions. Row/column totals (19, 128, 21,
  126, 147) reconcile. **Correct, matches the brief's derived values
  exactly (3-tier-only = 1, ablation-only = 3).**

No transposition found in either table. Per the task's own instruction
("if both tables are correct, log that and change nothing"), **no edit
was made.**

**Verification.** No file changed; the 226-page, exit-0, zero-undefined-
reference build from Task 9 already reflects this state. No new compile
was run for a task with no edit.

**Files touched:** none (`REMEDIATION_LOG.md` only).

---

## Task 11 — Note that the pooled §4.8.4 comparison is no longer fully matched

**Status: done.**

**Verified before editing** (already confirmed once in Task 1's
investigation, re-confirmed here):
`results_RECONCILED.json` → `pair_level_wilcoxon.mean_difference` =
**0.283**, over `n_pairs = 4` (pairs 1 and 2 having collapsed under
reconciliation, per `n_pairs_with_real_contrast = 4`).

**Fix.** Added the brief's proposed sentence verbatim after the pooled
3.614/3.322 figure in §4.8.4, stating that the pooled comparison is not
fully matched (four of twelve cards are unmatched) and that the
four-pair-restricted mean difference (+0.283) confirms the pooled figure
is not an artefact of the two collapsed pairs.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 226 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch4.tex`, `thesis_latex/main.pdf`.

---

## Task 12 — Qualify the Figure 4.18 source citation

**Status: done.**

**Fix.** Updated `fig:4-18`'s caption in `ch4.tex` §4.8.7 to fold the
existing "unaffected by reconciliation" sentence and the source citation
into a single qualified statement: `Source: analysis/results.json
(status-independent items; not affected by the reconciliation of §4.8.2,
which is why the pre-reconciliation analysis file remains the correct
source here)` — rather than leaving the two facts as separate,
juxtaposed sentences that read as an oversight next to Appendix D's
traceability claims.

**Sweep requested by the task.** `grep -n "analysis/results.json"` and
`"results.json"` (bare) across `ch4.tex` and `appD.tex`:
- `ch4.tex` fig:4-18 caption --- the one fixed above.
- `appD.tex`'s Chapter 4 artefact table, row for
  `fig_ch4_expert_scale_distributions` --- cites `results.json` for the
  same E/T/A figure. Status-independent (unaffected by reconciliation,
  same reasoning as fig:4-18), and the table's terse one-cell-per-source
  format is not the place for a parenthetical qualifier matching every
  other row's style --- left as is, logged as checked and correct.
- No other `results.json` (bare or `analysis/`-prefixed) citation found
  in either file; every other expert-eval citation in `ch4.tex` already
  points at a `_RECONCILED` file (confirmed by the earlier tasks' own
  reads of §4.8.2--4.8.5).

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 226 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch4.tex`, `thesis_latex/main.pdf`.

---

## Task 13 — Rebuild the Arabic abstract in sync with the English one

**Status: done**, plus one item fixed beyond the task's named scope (see below).

**Found while preparing this task, fixed first.** `abstract_en.tex`
itself still carried the stale pre-reconciliation "experts showed no
protective discrimination" framing (added by the *previous* 16-task
pass's Task 16, before this pass's Task 2 existed to catch it). Since
this task's job is to bring the Arabic abstract into sync with the
English one, syncing it to a still-wrong English sentence would have
propagated the error into a second language. Fixed first, with the same
"real but partial" framing already applied to `ch6.tex` in Task 2 of
this pass: "...against 56.9\% of unconfirmed ones --- discrimination
that is real but partial, since 57\% of uncorroborated recommendations
were still accepted for action."

**Arabic addition.** Added the Arabic equivalent of the two (now
corrected) English expert-sub-study sentences to
`abstract_ar_source.tex`, inserted at the matching position in paragraph
3 (between the ablation sentence and the sensitivity-analysis sentence,
mirroring the English paragraph's own order) and translating the
corrected framing rather than the original. Sourced every figure from
`Expert_Evaluation_assets/expert_evaluation/analysis/results_RECONCILED.json`:
mean C1--C5 3.614/3.322 (`case_ratings...` — already verified in Tasks 1
and 11), C6 70.8\%/56.9\% (`c6_would_act.confirmed/unconfirmed.proportion`,
already verified in Task 2), and 57\% (100 − 56.9, stated identically to
`ch4.tex` §4.8.5's own "57\% of unconfirmed recommendations were still
accepted"). Every numeral and percentage wrapped in `\textenglish{...}`,
per the file's own header warning against bare digits or `\LR{}`. No
existing Arabic sentence was reworded --- insertion only, confirmed by
diff.

**Rebuild.** `xelatex abstract_ar_source.tex`, 2 passes, exit 0, 0 fatal
errors, 1 page (unchanged --- the added sentence did not overflow the
page). Copied `abstract_ar_source.pdf` → `abstract_ar.pdf`. Removed the
build byproducts (`.aux`, `.log`, the intermediate `.pdf`) from the
`frontmatter/` directory rather than leaving them for git to pick up.

**Visual check of the embedded page, as required.** Recompiled
`main.tex` (2 passes) and rasterised the actual embedded Arabic page
(page 5 of the compiled PDF, immediately following the English abstract)
at 100 DPI. Read every numeral/percentage on the page left to right:
`1451`, `93.81%`, `291`, `94.59%`, `0.659`, `0.604`, `95.24%`, `4.88`,
`6.43%`, `10.00%`, `0.180`, and the five new figures `3.614`, `3.322`,
`5`, `70.8%`, `56.9%`, `57%`, followed by the existing `95.24%`, `4.76%`,
`6.43%`, `85.71%` — every one reads correctly in normal left-to-right
digit order; no reversed run found anywhere on the page.

**README.md check.** Grepped for any existing note flagging the Arabic
abstract as out of sync with the English one, or listing this as
outstanding --- none exists in `README.md` (the prior pass's flag was
recorded only in `REMEDIATION_LOG.md`, not in `README.md` itself), so
nothing needed removing here. `README.md`'s placeholder inventory and
page-count note are left for Task 18's full regeneration, run last, per
that task's own instruction.

**Verification.** Standalone Arabic doc: 2-pass XeLaTeX, exit 0, 1 page.
Full thesis: 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, **225 pages** (was 226; a one-page decrease consistent with
the `abstract_en.tex` sentence restructuring being slightly shorter than
the sentence it replaced, not with any content loss --- confirmed by the
visual check above that both abstracts contain everything they should).

**Files touched:** `thesis_latex/frontmatter/abstract_en.tex`,
`thesis_latex/frontmatter/abstract_ar_source.tex`,
`thesis_latex/frontmatter/abstract_ar.pdf`, `thesis_latex/main.pdf`.

---

## Task 14 — Settle the molding/moulding spelling split

**Status: done.**

**Decision applied as instructed:** `mould`/`moulded`/`moulding`/`moulder`
→ `mold`/`molded`/`molding`/`molder`, case-preserving, everywhere except
the four excluded categories.

**Method.** Wrote a case-preserving regex replacement
(`(Mould|mould)[a-zA-Z-]*` → stem-swapped, suffix preserved) and applied
it file by file rather than a single tree-wide pass, so each exclusion
could be handled explicitly.

**Replacement counts, by file:**
- `chapters/ch3.tex`: 16
- `chapters/ch5.tex`: 10
- `chapters/ch4.tex`: 2
- `chapters/ch6.tex`: 2
- `chapters/ch2.tex`: 3 (of 4 hits — see exclusion below)
- `appendices/appD.tex`: 1
- `appendices/appA.tex`: 1
- `papers_latex/paper1.tex`: 0 (both of its 2 hits excluded — see below)
- **Total replaced: 35.**

**Exclusions, all confirmed untouched by a final tree-wide grep:**
- `thesis_latex/references.tex` `ref47` (Muaz et al. bibliography entry)
  and `papers_latex/paper1.tex`'s own `\bibitem{muaz}` — published
  titles, never altered.
- `thesis_latex/chapters/ch2.tex` §2.1.2 and `papers_latex/paper1.tex`
  §2 (Search Protocol / Literature methodology): both quote the literal
  database search string `(``injection molding'' OR ``injection
  moulding'')`, combining both spellings deliberately to catch both
  variants in the actual searches run. This is a factual record of
  methodology, not a stylistic choice, and is outside the four
  categories the brief named explicitly but excluded for the same
  reason as the named ones (altering it would misstate what was
  searched) — logged as a fifth, judgement-call exclusion.
- `thesis_latex/appendices/appE.tex`: checked, zero `mould` hits present
  (the "verbatim blocks" exclusion named in the brief does not apply
  here since there is nothing to exclude).
- Quoted participant free text in `ch4.tex`/`ch5.tex`: checked
  individually — every quotation already uses `mold`, not `mould` (the
  participants themselves wrote `mold`), so this exclusion category had
  no hits to preserve either; the two `ch4.tex` and ten `ch5.tex`
  replacements counted above are all this thesis's own prose.
- `papers_latex/paper2.tex`: zero `mould` hits found; nothing to do.

**A bug caught and fixed during the pass.** The first automated attempt
at `paper1.tex`'s exclusion used a line-match pattern that did not
account for the `\emph{}` wrapping around the quoted search terms in
that file (present in `paper1.tex` but not in `ch2.tex`'s equivalent
unwrapped text), so it incorrectly matched and converted the second
`\emph{``injection moulding''}` in the OR clause to `molding`, producing
a nonsensical duplicated `(``injection molding'' OR ``injection
molding'')`. Caught by a targeted re-check of that exact line
immediately after the script ran (before compiling or committing) and
corrected back to the real search string. A full post-fix sweep
confirmed no other line was affected the same way and no duplicate-OR
corruption remains anywhere in either tree.

**Verification.** Thesis: 2-pass XeLaTeX, exit 0, 0 fatal errors, 0
undefined references, 225 pages (unchanged). Paper 1: 2-pass pdfLaTeX,
exit 0, 11 pages (unchanged), 0 overfull \verb|\hbox| (same as
documented baseline). Paper 2: 2-pass pdfLaTeX, exit 0, 16 pages
(unchanged), 0 overfull \verb|\hbox| (cleaner than the documented
baseline's two cosmetic warnings, i.e.\ no regression).

**Files touched:** `thesis_latex/chapters/{ch2,ch3,ch4,ch5,ch6}.tex`,
`thesis_latex/appendices/{appA,appD}.tex`, `papers_latex/paper1.tex`,
`thesis_latex/main.pdf`, `papers_latex/paper1.pdf`,
`papers_latex/paper2.pdf` (recompiled, unchanged content).

---

## Task 15 — Remove the C1–C8 notation collision

**Status: done.**

**Fix.** Renumbered `ch6.tex` §6.3's eight `\textbf{CN --- ...}` items to
`\textbf{Contribution N --- ...}`, spelled out, for N = 1..8. Fixed the
two internal cross-references that used the bare letter form
(Contribution 2's text: "generalising C1 beyond..." → "generalising
Contribution 1 beyond..."; Contribution 8's text: "a direct empirical
instance of C6's central claim" → "...of Contribution 6's central
claim") and the one external cross-reference (`ch6.tex` §6.4, F2's
title: "Testing the setpoint mechanism (C4)" → "...(Contribution 4)").
Left every expert-item C1--C7 reference (§3.9.6, §4.8, Appendix C,
Appendix D) untouched, as instructed --- confirmed by sweeping the whole
tree for `\bC[1-8]\b` outside the eight renamed headers and finding only
expert-item usages (Likert items, table rows, `ch3.tex`'s card-design
description, `appC.tex`'s instrument, `appD.tex`'s artefact rows), all
of which the task specifies stay as C1--C6/C7.

**Tooling note.** The header replacement required two attempts: sed and
an inline Python regex both silently matched zero occurrences on the
first try when the search pattern included an escaped backslash before
`textbf` (`\textbf{C1 ---`), despite `grep` confirming the identical
text was present. Diagnosed by progressively simplifying the pattern in
isolation; dropping the backslash from the pattern (matching on
`textbf{C1 ---` rather than `\textbf{C1 ---`, unambiguous either way
since no other context produces that substring) fixed it. Verified no
stray text was altered by the diagnostic attempts via `md5sum` before
and after each experiment on a disposable copy.

**Collision check across the other lettered lists, as the task
requested:**
- **E1--E8** (Explanation Satisfaction Scale): no other numbered list
  uses `E` anywhere in the tree. No collision.
- **A1--A5** (Adoption items): no other numbered list uses `A`. No
  collision.
- **T1--T8** (Trust scale) vs.\ Tier 1/2/3: the tier cascade is written
  out as "Tier 1/2/3" in every occurrence of main prose. The one bare
  `T1 -> T2 -> T3` appears inside a `\begin{verbatim}` code-docstring
  listing in `appendices/appE.tex` (`counterfactual_rca.py`'s reproduced
  header comment), in an unambiguous code-design-decision context,
  alongside the code constants `T1_TOP_K`, `T2_N_NEIGHBORS`,
  `T2_TOP_K` (also unambiguous, always suffixed). Not a reader-facing
  collision; not changed.
- **L1--L12** (Limitations) vs.\ "L2 distance" (the Euclidean norm,
  standard ML terminology): every instance of the norm is immediately
  followed by the word "distance," disambiguating it in place, unlike
  the bare "C4" that collided across two lists. Confirmed unambiguous,
  as the task's own parenthetical anticipated.
- **F1--F10** (Future work, now including this pass's F10 from the
  prior figures/content session) vs.\ "F1 score" (the classification
  metric, used repeatedly in Chapter 4): every instance is immediately
  adjacent to "macro," "weighted," or a numeric value, disambiguating it
  in place, the same pattern as L2. Confirmed unambiguous.

Only C1--C8 (contributions) vs.\ C1--C6 (expert items) had the genuine,
context-free collision the task named; that is the one fixed.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 225 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch6.tex`, `thesis_latex/main.pdf`.

---

## Task 16 — Map Chapter 1's contributions onto §6.3's

**Status: done**, plus one item fixed beyond the task's named scope (see below).

**Found while reading ch1.tex for this task, fixed first.**
Contribution 6 in `ch1.tex` §1.6 also carried the stale pre-reconciliation
"experts showed no protective discrimination against more than half of
the recommendations" framing --- a third instance of the same error
already fixed in `ch6.tex` (Task 2) and `abstract_en.tex` (Task 13).
Fixed with the same "real but partial" framing: "...against 56.9\% of
unconfirmed ones --- discrimination that is real but partial, since
57\% of the recommendations an independent model had declined to
corroborate were still accepted for action."

**Mapping constructed.** Read both lists in full (`ch1.tex` §1.6's six
Contributions, `ch6.tex` §6.3's eight, post-Task-15 renaming) and built
the correspondence by content rather than by number: Chapter 1's 1--3
restate directly as §6.3's 1--3; Chapter 1's 4 (the SHAP-plus-LIME
layer) has no separate §6.3 item and is folded into §6.3's Contribution
5 (the integration claim); Chapter 1's 5 (Quality 4.0 framework +
reproducible pipeline) splits across §6.3's Contributions 5 and 7;
Chapter 1's 6 restates directly as §6.3's Contribution 8. §6.3's
Contributions 4 and 6 have no Chapter 1 counterpart, both added after
Chapter 1 was drafted once the discussion chapter worked out the
measured-outcome mechanism (§5.2.1) and the graded validation protocol
(§5.2.4--5.2.5) respectively.

**Fix.** Added a two-column-plus-relationship table (`tab:6-1`, auto-
numbered as Table 6.1 --- confirmed no existing `tab:6-` collision in
`ch6.tex` before adding) at the head of §6.3, before the eight items are
restated, with one lead-in sentence. Neither list was renumbered, per
the task's instruction.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 overfull \verb|\hbox|, 226 pages (was 225; the added
table). Visually confirmed the table renders within margins with correct
row wrapping and the `Table~\ref{tab:6-1}` in-text reference resolves to
"Table 6.1."

**Files touched:** `thesis_latex/chapters/ch1.tex`,
`thesis_latex/chapters/ch6.tex`, `thesis_latex/main.pdf`.

---

## Task 17 — Reconcile the "active operating envelope" framing between thesis and paper 2

**Status: done.**

**Problem confirmed.** Three thesis passages (`ch3.tex` §3.6.4's "Tier
activation as an operating envelope" paragraph, `ch3.tex` §3.9.7's
chapter-summary paragraph, and `ch4.tex` §4.6's "Finding 2" title) all
called the tier cascade "an active operating envelope" unqualified.
`paper2.tex` states, for the same evidence, that it is "a specified
fallback at the default operating point rather than an active operating
envelope." Both are correct about different configurations, but stated
as if in tension, and both documents go to the same committee.

**Fix.** Adopted paper 2's framing in all three thesis passages, per the
brief, with the scope qualifier moved inside the claim itself:
- §3.6.4: "the cascade is a specified fallback [at the default
  configuration] ... becomes an active operating envelope only under a
  stricter acceptance threshold or a reduced iteration budget than the
  default."
- §3.9.7 (chapter summary): "a tier structure that is a specified
  fallback at the default configuration, becoming an active operating
  envelope only under a stricter acceptance threshold or a reduced
  iteration budget."
- §4.6 Finding 2's title: "The tier cascade is a fallback at the default
  configuration, an active envelope only under stricter settings." The
  body of Finding 2 (the activation counts: Tier 2 at 21/24 cases, Tier
  3 at 98/137 of 147) was **not touched** --- the sweep evidence stands,
  only the unqualified title phrase changed, per the brief's explicit
  instruction not to weaken the finding's substance. `paper2.tex` itself
  was not edited (the brief's fix is one-directional: bring the thesis
  into line with the paper, not the reverse). Confirmed by grep that no
  other passage quotes Finding 2's old title verbatim.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 226 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch3.tex`,
`thesis_latex/chapters/ch4.tex`, `thesis_latex/main.pdf`.

---

## Task 18 — Regenerate the placeholder inventory

**Status: done**, plus two adjacent stale facts fixed in the same file
(see below), run last as instructed.

**Problem confirmed.** `README.md`'s placeholder section said "Seven
application-page screenshots" while listing all eight page names beside
it (Model Forge, XAI Lab, RCA Investigator, Digital Twin, Smart Reports,
ISO 9001 Dashboard, Drift Monitor, Cycle History) --- cross-checked
against the authoritative checklist,
`thesis_assets/figures/appendix/README.md`, which already correctly
states 8.

**Fresh sweep.** Re-ran `grep -rn 'needsdone|\[Insert|TODO' thesis_latex/`
(excluding `README.md` and `main.aux`, per the task). Found one new
placeholder not in the previous inventory: the PMMA/polycarbonate
processing-window citation added to `ch3.tex` §3.2.7 by this session's
earlier content-incorporation pass (before this repair pass began) ---
correctly flagged with `\needsdone{}` at the time rather than left
uncited, but never added to this README's inventory. Also found one
`\needsdone{}` (`appG.tex` §G.2, "Complete the table...") that was
present at the last regeneration but had been folded silently into the
neighbouring bullet rather than getting its own line under "Standing
process reminders" --- given its own bullet now.

**Fix.** Corrected "Seven" → "Eight" in the screenshot bullet. Added the
PMMA/polycarbonate citation to "Needs a citable source." Added the
"complete the table" reminder to "Standing process reminders." Preserved
the existing four-category structure throughout, as instructed. Every
other bullet was re-verified against the fresh grep output and found
still accurate --- none needed further change.

**Two adjacent stale facts, found and fixed in the same file while here:**
- The "Project structure" section's `main.pdf` note still said "204
  pages as of the 2026-08-25 remediation pass" --- updated to 226 pages
  and 2026-08-26, matching this pass's final compile.
- The same section's `references.tex` note still said "[1]-[91]" ---
  updated to "[1]-[94]," the current range after the ProBayes, ENGEL
  brochure and Polenta-repository references added earlier this session.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 226 pages (unchanged --- `README.md` is not a LaTeX input).

**Files touched:** `thesis_latex/README.md`, `thesis_latex/main.pdf`
(recompiled, unchanged content, refreshed `main.aux` for the final
verification pass below).

---

## Final Verification Pass

Run after all 18 tasks, per the brief's own checklist.

**1. Fresh placeholder sweep.** `grep -rn 'needsdone|\[Insert|TODO' thesis_latex/`
(excluding `README.md`, `main.aux`, and `preamble.tex`'s own macro
definition): **25 hits**, every one accounted for under Task 18's
regenerated inventory (personal-input fields, the two citable-source
placeholders, the eight screenshot placeholders, and the standing
process reminders). `grep -n '\TODO{' papers_latex/*.tex`: 13 hits, all
pre-existing author/publication-logistics placeholders (correspondence
email, funding statement, OS version, supervisor confirmation, DOI/
release tagging) untouched by and outside the scope of all 18 tasks.

**2. Headline-figure consistency.** Grepped all 17 figures named in the
brief across `thesis_latex/` and `papers_latex/` --- all 17 present in
at least 3 files each, none at zero. Checked for stray variants of the
88.81pp circularity gap (patterns like "89pp", "88.8 points"): none
found. Checked the one incidental numeric coincidence worth naming:
"50.0" appears both as the LIME-cache hit rate (`ch4.tex`, self-explained
by its own adjacent sentence: exactly two queries per cycle by
construction) and as the ProBayes verifier confirmation rate (`ch5.tex`,
multiple consistent occurrences) --- two unrelated quantities that
happen to coincide numerically, each disambiguated immediately by
context; not a genuine inconsistency of the kind Task 3's 360-vs-365 or
Tasks 2/13/16's discrimination framing were.

**3. Expert-study characterisation sweep.** Grepped `distinguish`,
`indistinguishable`, `protective`, `no difference`, `over-reliance`
across `ch1.tex`, `ch4.tex`, `ch5.tex`, `ch6.tex`, `abstract_en.tex`.
Every hit that characterises the *expert-study* discrimination result
specifically (as opposed to the unrelated McNemar ablation
"indistinguishable" finding, or `ch1.tex`'s unrelated use of
"distinguishes" in its problem statement) states the reconciled
"partial, not absent" result consistently: `ch1.tex` Contribution 6
(fixed in Task 16), `ch4.tex` §4.8.5, `ch5.tex` §5.2.3, `ch6.tex` §6.2.4
(fixed in Task 2), and `abstract_en.tex` (fixed in Task 13). No
remaining "no protective discrimination" or equivalent absolute framing
found anywhere.

**4. Cross-reference integrity.** 2-pass XeLaTeX: exit 0, 0 fatal (`! `)
errors, **0 undefined references**. Multiply-defined labels required a
second look: a first `grep -c "multiply defined"` reported 6 (3 distinct
pairs), but this undercounted --- the log line-wraps at 80 columns and
had split "multiply defined" itself across two lines for one warning,
hiding a 4th distinct label from a naive contiguous-string grep. A
broader search (`grep -n "hyperparameter"`) recovered it. Investigating
the true set of 4 (`expert-evaluation-sub-study`, `summary`,
`hyperparameter-provenance-and-deviation-analysis`, `tab:d-5`) by
locating every `\hypertarget`/`\label` with each name:
- `expert-evaluation-sub-study` (`ch3.tex` vs.\ `ch4.tex`), `summary`
  (`ch3.tex` vs.\ `ch5.tex`), and
  `hyperparameter-provenance-and-deviation-analysis` (`ch3.tex` vs.\
  `appB.tex`) are pandoc-conversion artefacts confirmed present before
  this repair pass began (visible in this log's very first task-1
  compile) and before the original 16-task pass, per that log's own
  final verification section. None of the 18 tasks in this pass named
  or touched any of these three; left as is, out of scope.
- `tab:d-5` (`appD.tex` line 306 vs.\ line 388), however, was traced to
  **this session's own earlier work**: line 306 is the original
  "Narrative data exhibits" table; line 388 is the second-dataset-probe
  scripts table added when §D.8 was created earlier this session, which
  reused an already-taken label instead of a free one. Since this one is
  attributable to work already touched in this repair pass's own file
  (Task 8 edited that same table's caption text) and the fix is a
  trivial, zero-risk rename with no existing cross-reference to break
  (confirmed by grep before renaming), **fixed**: `tab:d-5` → `tab:d-7`
  (the next free number in that appendix; `tab:d-6` is already used by
  the neighbouring table). Recompiled and confirmed the duplicate is
  gone and no new collision was created.
- **Net result: 3 pre-existing, out-of-scope multiply-defined labels
  remain** (6 warnings with `@cref` variants) --- not the "zero" the
  checklist asked to confirm, and that discrepancy is recorded here
  rather than the checklist item being marked satisfied on an
  undercounted grep.

**5. Compile.**
- **Thesis:** 2-pass XeLaTeX, exit 0, **226 pages** (was 225 pre-Task-1,
  per the session's baseline before this pass; growth across the pass is
  accounted for in Tasks 7 and 16's own page-count notes, and this
  final tab:d-5 fix does not change the page count).
- **Paper 1:** 2-pass pdfLaTeX (verified in Task 14, unchanged since ---
  no paper file was touched after Task 14), exit 0, 11 pages, 0 overfull
  \verb|\hbox| (cleaner than the documented baseline, no regression).
- **Paper 2:** 2-pass pdfLaTeX (verified in Task 14, unchanged since),
  exit 0, 16 pages, 0 overfull \verb|\hbox| (cleaner than the documented
  baseline's two cosmetic warnings, no regression).

**6. Known pre-existing warning.** Searched the current compile log for
`Missing character` (the specific `→ in font ectt1000!` warning
documented in the original 16-task pass's final verification, said to
be pre-existing and out of scope): **zero occurrences found anywhere in
the current log.** The warning is no longer present --- not fixed by
this pass (no task touched `ch4.tex` §4.5.3's font handling), and its
disappearance is not otherwise explained by this pass's changes; noted
here as a pleasant discrepancy rather than claimed as a fix.

**Files touched in this final pass:** `thesis_latex/appendices/appD.tex`
(the `tab:d-5`→`tab:d-7` rename), `thesis_latex/main.pdf`.

---

# Repair Pass 2

Third pass, addressing defects in the machine-context/melt-temperature/
actionability material added by the content session that ran alongside
Repair Pass 1. Same rules as before, plus: narrowing an overstated claim
is not softening a finding, and nothing here reopens a Repair Pass 1
decision.

---

## Task 1 — Repair the circular corroboration claim in §3.2.6

**Status: done.**

**Verified before editing.** Read both passages in full.
`feature_specification.json` confirms `SKs -- Clamping force peak
value`: min 894.8, max 946.5 (matching the thesis exactly); the 1,000 kN
rating is from the ENGEL specification table in §3.2.6 itself. Confirmed
the circularity: the kN reading is *inferred* from the 1,000 kN rating
(§A.3), and §3.2.6 then checks the resulting kN values against that same
1,000 kN rating and calls the fit "independent corroboration" --- the
inference restated, not new evidence.

**Fix, ch3.tex §3.2.6.** Replaced the corroboration sentence with the
brief's proposed wording (lightly adapted for the surrounding prose),
keeping all three moves: restrict the claim to parameters with both a
stated rating and a published unit convention; name closing/clamping
force as excluded because their unit is itself inferred from the rating
being checked; name melt temperature as excluded per §3.2.7. Folded in
Task 2's fix in the same edit (see below).

**Fix, appA.tex §A.3.** Reworded the force-unit paragraph so the kN
reading is presented as the only physically plausible interpretation ---
at newtons the values would place the machine at roughly 0.09\% of rated
force (908 / 1,000,000), too small to hold a mold shut against injection
pressure --- rather than as corroborated by the machine's rating. Added
one explicit sentence stating this is an inference from the rating, not
independent evidence, since the reading is what produces the fit.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 6 multiply-defined warnings (3 distinct labels, all
pre-existing and out of scope --- see Task 10 below), 226 pages
(unchanged).

**Files touched:** `thesis_latex/chapters/ch3.tex`,
`thesis_latex/appendices/appA.tex`, `thesis_latex/main.pdf`.

---

## Task 2 — Correct the coverage overstatement in the same sentence

**Status: done — subsumed by Task 1's edit, per that task's own instruction.**

**Count, stated explicitly as required.** The observed-ranges table
lists **8** of the thirteen parameters. Of those 8, **5** carry a stated
rating (clamping force peak, torque peak, specific injection pressure
peak, shot volume, screw position) and **3** carry `---` (closing force,
cycle time, mold temperature) because the specification states no
rating for them. Only 5 of 13 parameters are actually checked against
anything.

**Fix.** Task 1's replacement wording already restricts the claim to
"every parameter for which the specification states a rating," so the
"every parameter in the dataset" overstatement is resolved by that edit.
Added one further clause to the same paragraph (not just the table's
italic note, which the brief offered as one option) stating the 8-vs-5
counts directly: "three of the eight rows... carry no rating at all and
are shown for context rather than as part of this check."

**Verification.** Covered by Task 1's compile (2-pass XeLaTeX, exit 0,
226 pages).

**Files touched:** none beyond Task 1's edit to `chapters/ch3.tex`.

---

## Task 3 — Correct the mold-temperature control band in §3.2.7

**Status: done.**

**Problem confirmed.** `ch3.tex` §3.2.7 said mold temperature was
"controlled to within 3.8 °C of its mean" --- describing a band ±3.8 °C
wide (7.6 °C total), twice the real 3.75 °C total range, and not even
what §3.2.6's own table implied (78.4 to 82.2, a difference of 3.8
computed from *rounded* endpoints, still a range rather than a
half-width).

**JSON values used, logged exactly as instructed.**
`thesis_assets/data/feature_specification.json` → `Mold temperature`:
`min = 78.409`, `max = 82.159`, `std = 0.428813`. Difference of min/max
= **3.750** (exact); std rounds to the already-correctly-stated
**0.43 °C**.

**Fix.**
- `ch3.tex` §3.2.6's observed-ranges table: `78.4 -- 82.2 °C` →
  `78.409 -- 82.159 °C`, i.e.\ the JSON's own precision, so the range
  shown and the range quoted elsewhere are literally the same
  subtraction rather than two independently-rounded numbers that happen
  to look close.
- `ch3.tex` §3.2.7: "controlled to within 3.8 °C of its mean" → "whose
  entire observed range spans 3.750 °C," matching the brief's proposed
  wording and now consistent with the corrected §3.2.6 table.
- `ch5.tex` §5.3.6's change-magnitude table already stated `3.750 °C`
  for the same quantity --- checked, already correct, not touched.

**Sweep for other stale copies, as instructed.** `grep -rn "3\.8.*°C|
within 3\.8|controlled to within"` and `grep -rn "78\.4 -- 82\.2"`
across `chapters/*.tex appendices/*.tex`: zero further hits after the
fix above.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 6 multiply-defined warnings (unchanged, pre-existing), 226
pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch3.tex`, `thesis_latex/main.pdf`.

---

## Task 4 — Close the §3.2.7 processing-window citation from the existing bibliography

**Status: not done — stopped per the task's own explicit fallback
instruction. No change made to any thesis file.**

**Step 1, completed: both candidate references already exist.**
`grep -n "Kazmer|Rosato" thesis_latex/references.tex` found both already
present and already in use elsewhere in the thesis:
- `\bibitem{ref2}` --- D. O. Kazmer, *Injection Mold Design Engineering*,
  2nd ed. Munich: Hanser, 2016.
- `\bibitem{ref3}` --- D. V. Rosato and M. G. Rosato, *Injection Molding
  Handbook*, 3rd ed. Boston: Kluwer Academic, 2000.

These are the identical two works `paper1.tex`'s bibliography carries
(as `kazmer2016` and `rosato2000`) and the same two the brief names.
**No new reference needs to be added; [2] and/or [3] would be cited if
verification succeeded.** This is a materially useful finding even
though the task does not complete: whoever next has physical or
institutional access to either book can close this in one step, citing
an existing bibliography entry rather than adding one.

**Step 3, attempted and failed: could not confirm the quoted figures
against either source.** Two `WebSearch` queries ("Rosato Injection
Molding Handbook PMMA acrylic melt temperature mold temperature
processing conditions"; a second targeting Rosato's appendix processing
tables by name) surfaced only general third-party PMMA processing
guides (Teknor Apex's datasheet, prototool.com, and similar), not the
content of either Kazmer's or Rosato's book. These general sources give
figures in the same neighbourhood as the thesis's claimed 220--250 °C
melt / 60--90 °C mold (one gives 205--230 °C melt / 60--80 °C mold,
another 210--270 °C melt) but are not Kazmer or Rosato, and do not
constitute verification of what those two specific, already-cited books
state. A `WebFetch` of Rosato's Google Books listing showed only a
chapter-title table of contents ("Plasticizing," "Molding Materials,"
"Thermal Properties and Processability") with no excerpt text or
numerical data reachable through that preview.

**Decision.** Per the task's explicit instruction --- "If neither
reference is available to consult in full, do not cite it on the
strength of its title... log that, leave the \verb|\needsdone{}| in
place, and stop" --- **no citation was added, the placeholder was not
removed, and `README.md`'s "Needs a citable source" entry was not
touched**, since the item remains genuinely open. General web
corroboration that the figures are "in the right neighbourhood" is not
the same claim as "Kazmer or Rosato states this," and given Appendix G's
own record of a prior citation-fabrication incident, the two must not be
conflated. This task is logged as attempted, not completed, so the next
person to pick it up does not need to repeat the (unsuccessful) search
before going straight to a library copy of either book.

**Verification.** No file changed; the compiled state is the one
confirmed at the end of Task 3 (2-pass XeLaTeX, exit 0, 226 pages). No
new compile was run for a task with no edit.

**Files touched:** none.

---

## Task 5 — Harmonise the two processing-window statements

**Status: done.**

**Problem confirmed.** `appA.tex` §A.3 independently stated "Melt
temperatures for optical thermoplastics used in road lenses are
typically in the range 220--300 °C," while `ch3.tex` §3.2.7 separately
stated PMMA melt processing "in the region of 220 to 250 °C" --- two
different, both-uncited ranges for closely related claims, sitting
close enough in the same document that a careful reader would compare
them.

**Fix.** Removed §A.3's independent range and replaced it with a
deferral to §3.2.7, per the brief's proposed wording: "Melt temperatures
for the thermoplastics used in optical components are far higher than
this" (kept, since it supports §A.3's own point that 106.9 °C cannot be
an absolute melt reading), with the specific figures and their source
now stated in one place only. This does not depend on Task 4 having
closed the citation --- it only concentrates what was previously two
independently-stated, uncited ranges into one, at the location that
already carries the \verb|\needsdone{}| flag for it.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 6 multiply-defined warnings (unchanged, pre-existing), 226
pages (unchanged).

**Files touched:** `thesis_latex/appendices/appA.tex`,
`thesis_latex/main.pdf`.

---

## Task 6 — Move the §3.2.7 argument to Chapter 5, keep the description in Chapter 3

**Status: done — full move, not the fallback minimal option.**

**Split performed.** `ch3.tex` §3.2.7 now contains only: the observation
that one parameter doesn't admit the reading its name implies, the
recorded melt/mold values and the 25.6 °C differential, and one sentence
stating this is a data-provenance observation whose finding §5.1.4
develops. Moved to a new subsection in `ch5.tex`, inserted immediately
after §5.1.3 (which already discusses this channel's SHAP ranking) and
carrying the same title, "A Channel That Resists Physical
Interpretation": the processing-window argument (with its
\verb|\needsdone{}| unchanged --- Task 4 left it open, so it moves as
is), the "three independent lines of evidence" framing, the
internal-spread argument, the expert-corroboration argument, the "what
is/is not claimed" qualification, and the counterfactual-cannot-be-
enacted conclusion.

**Insertion point chosen to minimise renumbering.** Inserting *after*
§5.1.3 rather than before it means the seven existing hard-coded
"§5.1.3" references tree-wide (`ch3.tex`, `ch4.tex` ×1, `ch5.tex` ×3,
`ch6.tex`, `appA.tex`) all remain correct unchanged --- only the one
subsection that used to be §5.1.4 ("The Error Structure and the
Decision-Threshold Question") shifts to §5.1.5, confirmed via
`main.aux` (`\newlabel` gives `{5.1.4}` for the new subsection and
`{5.1.5}` for the old one). The one hard-coded "§5.1.4" reference
tree-wide (`ch6.tex` F9) was updated to §5.1.5.

**Cross-reference sweep, as instructed.** `grep -rn "3\.2\.7"` across
`thesis_latex/` after the move, six further hits beyond the two new
subsections' own text, each checked and corrected where the referent
had moved:
- `appA.tex` §A.3: "§3.2.7 gives the figures and the source... and
  develops the finding further" --- **wrong now**, split into "§3.2.7
  gives the recorded melt and mold values... and §5.1.4 develops the
  finding."
- `ch3.tex` §3.2.6: "excluded for the reason developed in §3.2.7" ---
  still basically true (§3.2.7 states the differential) but
  incomplete; expanded to "described in §3.2.7 and developed in
  §5.1.4."
- `ch4.tex` §4.3.1: "§3.2.7 develops that finding" --- **wrong now**,
  corrected to §5.1.4.
- `ch4.tex` §4.8.7: "the melt/mold temperature pair described in
  §3.2.7" --- still correct, §3.2.7 still describes the pair; not
  changed.
- `ch4.tex` §4.8.7: "corroboration reached independently... treated
  there [§3.2.7] as corroboration" --- **wrong now**, the
  corroboration argument moved; corrected to §5.1.4.
- My own new §5.1.4 text originally carried a self-referential "(§3.2.7)"
  citation for the 73.3 °C spread fact, which is not actually stated in
  the trimmed §3.2.7 --- removed rather than left as an inaccurate
  citation.

**A duplicate label caught before it could ship.** The new §5.1.4
subsection was first given the identical `\hypertarget`/`\label` name as
the unchanged `ch3.tex` §3.2.7 subsection (both titled "A Channel That
Resists Physical Interpretation"), which the first post-edit compile
caught immediately: multiply-defined-label count rose from 6 to 8.
Renamed the `ch5.tex` copy to
`a-channel-that-resists-physical-interpretation-discussion`; no
existing `\ref` pointed at either name by the shared string, so nothing
else needed updating. Recompiled and confirmed the count returned to 6
(the pre-existing three, unrelated to this task).

**Left for Task 7, deliberately not touched here.** The "§4.8.7" cross-
reference inside the moved content (pointing at the expert free-text
material) is correct \emph{today} and will need updating once Task 7
renumbers that subsection --- per Task 7's own note ("run Task 6 first
and resolve this reference once"), left as is here so it is resolved
exactly once, in Task 7, rather than twice.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 6 multiply-defined warnings (pre-existing, confirmed
unchanged after the duplicate-label fix), 226 pages (unchanged --- the
move relocates roughly a page's worth of text rather than adding it).

**Files touched:** `thesis_latex/chapters/ch3.tex`,
`thesis_latex/chapters/ch4.tex`, `thesis_latex/chapters/ch5.tex`,
`thesis_latex/chapters/ch6.tex`, `thesis_latex/appendices/appA.tex`,
`thesis_latex/main.pdf`.

---

## Task 7 — Promote the §4.8 free-text material to its own subsection

**Status: done.**

**Fix.** Created a new subsection, **"Free-Text Responses,"** immediately
after §4.8.7 ("Explanation, Trust, and Adoption") in `ch4.tex`, and
moved all four argument-bearing blocks into it unreworded: the
conflicting-time-parameter and training-data themes; "A fourth theme:
experts challenged the data, not only the recommendations" (both quote
blocks and the corroboration sentence); "One of the judgements... does
not survive scrutiny"; and "A construct-validity note, declared rather
than corrected for." Left in §4.8.7: the figure, the E/T/A score
paragraph, and the "§4.8.4 and this subsection compound" paragraph,
since that one is actually about explanation/trust (E7, E8), not free
text. Confirmed via `main.aux`: Free-Text Responses resolves to
**§4.8.8**; Threats to Validity, unchanged in content, shifts to
**§4.8.9**.

**Pre-placed Task 8's policy sentence.** Since this task creates the
"first point free text is quoted" location Task 8 needs, added Task 8's
required one-sentence policy statement (verbatim reproduction, errors
left uncorrected, bracketed glosses used sparingly) as the opening
sentence of the new subsection now, rather than re-opening this exact
spot for Task 8. Task 8 itself still does the actual reconciliation
against `free_text_responses.csv` that makes the sentence's claim true.

**Cross-reference sweep, as instructed.** `grep -rn "4\.8\.[0-9]"` across
`chapters/*.tex appendices/*.tex`, every hit checked against the
resolved numbers:
- Three references to the old §4.8.8 (Threats to Validity) --- `ch4.tex`
  §4.8.1 Recruitment ("stated as a limitation in §4.8.8"), §4.8.2 ("§4.8.8
  discusses what the correction itself implies"), §4.8.5 ("caveats on
  statistical resolution in §4.8.8") --- all **updated to §4.8.9**.
- Two references to the melt/mold material that moved --- `ch5.tex`
  §5.1.4-discussion ("the theme is reported in §4.8.7") and `appA.tex`
  §A.3 ("the sub-study of §4.8.7") --- both **updated to §4.8.8**.
- All remaining hits (§4.8.2, §4.8.3, §4.8.4, §4.8.4--4.8.5, §4.8.7 for
  the *actual* E/T/A figure) refer to subsections that did not move ---
  confirmed correct, left unchanged.

**appD.tex re-audit, as instructed.** All four §4.8-tagged rows
(`fig_ch4_expert_c1c5_diverging` at 4.8.4, `fig_ch4_expert_c6_behavioural`
at 4.8.5, `fig_ch4_expert_scale_distributions` at 4.8.7,
`tbl_ch4_expert_items_by_status` at 4.8.4) reference subsections that
did not move --- re-verified against `main.aux`, none needed correction.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 6 multiply-defined warnings (pre-existing, unchanged), 226
pages (unchanged --- the new subsection heading and policy sentence add
negligible length; content is nearly all relocated within the same
chapter).

**Files touched:** `thesis_latex/chapters/ch4.tex`,
`thesis_latex/chapters/ch5.tex`, `thesis_latex/appendices/appA.tex`,
`thesis_latex/main.pdf`.

---

## Task 8 — Adopt and apply a single quotation policy for participant free text

**Status: done.**

**Policy adopted, as instructed.** Verbatim reproduction, no `[sic]`;
spelling/typing errors are the participants' own and are left
uncorrected. Stated once, as the opening sentence of `ch4.tex` §4.8.8
(pre-placed there during Task 7, confirmed here as appearing exactly
once across `ch4.tex`/`ch5.tex`/`appC.tex`).

**Full reconciliation performed.** Extracted every quoted string in the
three files (`grep -o 'emph{``[^}]*''}'`) and checked each character for
character against
`Expert_Evaluation_assets/expert_evaluation/analysis/free_text_responses.csv`.
Fifteen distinct participant quotations found (two of them --- the
"amd" quote and the "conflict" theme framing --- appearing once each in
both `ch4.tex` and `ch5.tex`). `appC.tex` carries no participant-
attributed quotations at all (its one quoted string is instrument
wording written by the researcher, not free text), so nothing there
needed reconciling.

**Four silent corrections found and restored, logged individually as
instructed:**
| File | Quotation (corrected form) | Original (CSV) |
|---|---|---|
| `ch4.tex`, `ch5.tex` (both) | "...bw plast time \textbf{and} time to fill..." | P08, Q3: "...bw plast time \textbf{amd} time to fill..." |
| `ch4.tex` | "\textbf{assessing}... via \textbf{explanations}... we must \textbf{assess}..." | P11, Q1: "\textbf{assesing}... via \textbf{explinations}... we must \textbf{asses}..." |
| `ch4.tex` | "...from \textbf{our} machines and be inspected manually" (parenthetical dropped) | P03, Q1: "...from \textbf{out} machines and be inspected manually \textbf{(training data)}" |
| `ch5.tex` | "mold side parameters that is \textbf{absent} here..." | P11, Q2: "...that is \textbf{abcent} here..." |

All four restored to the CSV's exact wording; the dropped "(training
data)" parenthetical was reinstated rather than left silently truncated,
since it is the participant's own clarifying annotation.

**Eleven quotations already matched the CSV exactly** and were left
untouched (including all of card C5's and U2's quoted blocks, the three
plasticising-time quotations in `ch5.tex` §5.4 L1, and both remaining
free-text themes).

**A judgement call, stated explicitly rather than silently decided.**
The CSV consistently records a space before commas in several entries
(e.g.\ "Time \textbf{ ,} melt temp \textbf{ ,} time to fill," "abcent
here \textbf{ ,} they"), which the already-typeset quotations normalise
to standard spacing. This was \emph{not} corrected, on the judgement
that the brief's own fix language and worked example concern
word-level content ("restore any silently corrected \emph{word}"; the
one named example, "absent" vs.\ "abcent," is a spelling substitution),
not inter-token whitespace, and that reproducing a CSV export's comma-
spacing artefact character-for-character would read as a LaTeX
typesetting defect rather than as testimony. If this judgement is
wrong, every affected quotation is listed above (item F: "zdx plast.
Time, melt temp, time to fill") and the fix is mechanical.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 6 multiply-defined warnings (pre-existing, unchanged), 226
pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch4.tex`,
`thesis_latex/chapters/ch5.tex`, `thesis_latex/main.pdf`.

---

## Task 9 — Verify the ProBayes dataset title against the published record

**Status: done — one citation corrected, one orphaned citation added, one
partially verified and left as is.**

**1. ProBayes title (ref92 / appD.tex Table D.6), verified via `WebFetch`
of the DOI's landing record** (`https://doi.org/10.23728/b2share.03133fb279294389a15baefd55e4257a`
→ `https://b2share.eudat.eu/records/03133fb279294389a15baefd55e4257a`):
- **Exact published title:** "Injection-Molding Production Data with
  Quality Labels" (Title Case, hyphenated, American "Molding").
- **Creators, in order:** Lambers, Jonathan; Schüder, Jakob; Krauß,
  Jonas.
- **Year:** 2022.
- `appD.tex` Table D.6 already reads "ProBayes (``Injection-Molding
  Production Data with Quality Labels'')" --- **matches exactly**, no
  change needed. `ref92` renders the same title in sentence case
  ("Injection-molding production data with quality labels"), consistent
  with this bibliography's own IEEE sentence-case convention for every
  other entry (confirmed by spot-checking several neighbouring
  entries) --- this is house style applied to a title, not an altered
  spelling, and the brief's concern (mold vs.\ mould) does not arise
  since the true title already uses American "Molding." **No change to
  `ref92`.**

**2. `ref94` (Polenta GitHub repository), verified via `WebFetch` of the
repository page:** the repository's actual associated paper title is
**"A Comparison of Machine Learning Techniques for the Quality
Classification of Molded Products"** (Information, 2022, vol. 13, no.
6, art. 272, DOI 10.3390/info13060272) --- this is the same paper
already cited as `ref5`. `ref94` as written invented a different,
paraphrased title, "Machine learning for quality prediction in plastic
injection molding," which matches neither the repository's literal name
nor its real associated paper. **Corrected** to cite it accurately as
the code/data repository for the paper already cited as `ref5`, using
that paper's real, verified title rather than a paraphrase.

**An orphaned reference found and closed.** `grep -rn "94{]}"` across
every chapter and appendix found **zero citations of `ref94` anywhere
in the thesis body** --- it existed in the bibliography but was never
referenced (`ref92` and `ref93`, by contrast, are each cited multiple
times). Added a citation at the one place the thesis already asserts
the fact `ref94` supports: `ch3.tex` §3.2.1's "it is fully reproducible.
Both the data and the comparison source code were publicly released"
now reads "...were publicly released {[}94{]}."

**3. `ref93` (ENGEL brochure): partially verified, left unchanged.**
Two `WebSearch` results independently confirm "e-mac ---  Electric.
Efficient. Compact \& precise." as ENGEL's genuine marketing tagline
for this product line, corroborating the cited title. Attempted to
verify the specific "edition EN 2017-10" code and the numeric
specification table (clamping force, screw options, stroke volume,
etc.) against the actual brochure content: one candidate PDF's
extractable metadata identified it as an unrelated 2014 marketing
asset, not the technical datasheet; a second candidate (DirectIndustry's
hosted catalogue) returned HTTP 403 and could not be fetched. **The
title is corroborated; the exact edition code and the specification
numbers were not directly confirmed against brochure text.** This is
stated rather than papered over. Separately, and for what it is worth:
every one of the specification numbers cited from `ref93` was already
cross-checked in an earlier session against the actual raw dataset
(`data/raw/raw_data.csv`) and found to produce clean, physically
sensible utilisation percentages (89--95\% of clamping force, etc.),
which is indirect corroboration that the rating figures are
approximately right for a real e-mac 310/100, though not a substitute
for reading the brochure itself. Left as is; not asserted as fully
verified.

**4. Sweep of `references.tex` for any altered mold/moulding title, as
instructed.** `git log --oneline -- thesis_latex/references.tex`: four
commits touch this file (initial LaTeX import, the DOI-markup-repair
task, the ProBayes integration, and the recent figures/content
session); **Repair Pass 1's Task 14 (the mould→mold sweep) does not
appear in this list**, confirming `references.tex` was correctly
excluded from that sweep and no title was silently altered by it.
Manually reviewed every `mold`/`mould` occurrence in the file (14
entries): `ref2` (Kazmer, "Mold," American), `ref3` (Rosato, "Molding,"
American), `ref47` (Muaz et al., "moulding," British --- this paper's
own genuine spelling, untouched since references.tex was never swept),
and the eleven ordinary "injection molding" mentions in other titles,
all internally consistent with each paper's own real title. No
alteration found.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 6 multiply-defined warnings (pre-existing, unchanged), 226
pages (unchanged --- one bracketed citation number added).

**Files touched:** `thesis_latex/references.tex`,
`thesis_latex/chapters/ch3.tex`, `thesis_latex/main.pdf`.

---

## Task 10 — Eliminate the three multiply-defined labels

**Status: done. Warning count: 6 → 0.**

**Pre-rename check, as instructed.** Searched for every `\ref`,
`\autoref`, `\cref`, and `\hyperlink` targeting any of the three
collided names across `chapters/*.tex appendices/*.tex`: **zero hits
for all three.** Every cross-reference in this document uses hard-coded
"§N.N" prose text rather than LaTeX's own referencing macros (confirmed
repeatedly across both remediation passes), so renaming either half of
a colliding pair could not silently redirect a working link --- there
were no links to redirect.

**Fix.** Kept the first-encountered definition of each pair (by document
order: `ch3.tex` precedes `ch4.tex`, `ch5.tex`, and the appendices in
every case) and renamed the second:
- `expert-evaluation-sub-study` (`ch4.tex` §4.8) →
  `expert-evaluation-sub-study-results`
- `summary` (`ch5.tex`, chapter summary) → `summary-ch5`
- `hyperparameter-provenance-and-deviation-analysis` (`appB.tex`) →
  `hyperparameter-provenance-appendix`

**Check for further collisions, using a wrap-tolerant search as
instructed** (the log wraps at 80 columns and had previously hidden one
of the four warnings from a naive contiguous-string `grep`, discovered
during Repair Pass 1's final verification): `tr -d '\n' < main.log |
grep -o "multiply defined"` and a second, independently-constructed
wrap-tolerant pattern, both run after the rename. **Zero occurrences,
by both methods.** No further pandoc-generated hypertarget collision
exists anywhere in the current document.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, **0 multiply-defined labels** (was 6: 3 distinct pairs), 226
pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch4.tex`,
`thesis_latex/chapters/ch5.tex`, `thesis_latex/appendices/appB.tex`,
`thesis_latex/main.pdf`.

---

## Task 11 — Confirm the vanished arrow character

**Status: done — benign explanation confirmed, no change needed.**

**Investigation.** Located every raw `→` character currently in
`ch4.tex` (four instances: the confusion-matrix discussion in §4.2.4,
twice; my own Task 11-of-Pass-1 addition in §4.8.4; the RQ4c summary
table). **None sits inside a `\texttt{}` (or other monospace) context**
--- confirmed by grepping for `→` inside `\texttt{...}` across every
chapter and appendix, tree-wide: zero hits anywhere in the document.
The originally-documented passage, §4.5.3's "10.00\% against 6.43\%"
discussion, was located directly (`ch4.tex` line 994) and now reads
"10.00\% against 6.43\% on test," phrased with the word "against"
rather than an arrow --- there is no arrow character at that location
to drop or preserve.

**Determination: the sentence was reworded, not silently damaged.**
Since the `ectt1000` warning specifically names a typewriter/monospace
font, and no arrow anywhere in the current document sits in a monospace
context, the original passage must have contained a raw arrow inside a
`\texttt{}` block at some earlier point in this thesis's extensive
editing history and been rephrased since (removing the arrow along with
whatever surrounded it), rather than the character being silently
stripped from otherwise-unchanged, still-arrow-bearing text. This is
the benign of the two explanations the task named.

**Visual confirmation, as required.** Rasterised the actual compiled
page containing two of the four current arrows (`main.pdf`, the
confusion-matrix discussion): both "\emph{Waste} → \emph{Acceptable}"
and "\emph{Acceptable} → \emph{Waste}" render correctly and legibly at
100 DPI, with no missing-glyph box or fallback character. Combined with
zero `Missing character` warnings anywhere in the current compile log
(confirmed independently during Repair Pass 1's own final verification
and reconfirmed here), every arrow presently in the thesis renders
correctly.

**No restoration was needed, and none was performed** --- there is
nothing to restore; the passage that used to trigger the warning no
longer contains the character type that triggered it.

**Verification.** No file changed; the 226-page, exit-0, zero-undefined-
reference, zero-multiply-defined-label build from Task 10 already
reflects this state. No new compile was run for a task with no edit.

**Files touched:** none.

---

## Final Verification Pass (Repair Pass 2)

Run after all 11 tasks, per the brief's own checklist.

**1. Compile.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, **0 multiply-defined labels** (Task 10 makes this
achievable for the first time across both remediation passes; confirmed
by two independently-constructed wrap-tolerant searches over the raw
log, not a naive contiguous-string grep), **226 pages** (unchanged from
the state at the end of Repair Pass 1 --- this pass's eleven tasks
relocate, correct, and reword content rather than adding to it net).

**2. Cross-reference sweep.** Resolved the full §4.8 and §5.1 subsection
lists from `main.aux` (not by eye):
- §4.8: 4.8.1 Participants and Procedure -- 4.8.2 Instrument Design --
  4.8.3 Analysis -- 4.8.4 Case Ratings -- the Central Result -- 4.8.5
  Behavioural Intention (C6) -- 4.8.6 Session-Position Effect -- 4.8.7
  Explanation, Trust, and Adoption -- **4.8.8 Free-Text Responses (new)**
  -- **4.8.9 Threats to Validity (shifted from 4.8.8)**.
- §5.1: 5.1.1 Why Random Forest Performs Well -- 5.1.2 Agreement with
  the Reference Study -- 5.1.3 What the SHAP Attributions Say About the
  Process -- **5.1.4 A Channel That Resists Physical Interpretation
  (new)** -- **5.1.5 The Error Structure and the Decision-Threshold
  Question (shifted from 5.1.4)**.

Grepped every occurrence of `3\.2\.7`, `4\.8\.[0-9]`, and `5\.1\.[0-9]`
across every chapter and appendix (40 distinct hits) and checked each
against the resolved lists above. **All 40 correct.** None required
further correction beyond what Tasks 6 and 7 already fixed.

**3. Quotation reconciliation.** The Task 8 policy sentence ("Responses
are reproduced exactly as written...") appears **exactly once**, in
`ch4.tex` §4.8.8, confirmed by grep across every chapter and appendix.
All four restorations from Task 8 (the "amd" quote in both `ch4.tex`
and `ch5.tex`, the "assesing"/"explinations"/"asses" quote, the "out
machines... (training data)" quote, and the "abcent" quote) remain
present and correct after every subsequent task's edits.

**4. Citation integrity.** Every reference touched in this pass, with
what was verified against what:
- `ref92` (ProBayes) --- verified via `WebFetch` of the DOI's landing
  record; title, author order, and year all match exactly; **not
  altered**.
- `ref93` (ENGEL brochure) --- title tagline corroborated by two
  independent `WebSearch` results; the specific edition code and
  specification table **not** directly confirmed against brochure text
  (access blocked); **not altered, not overclaimed**.
- `ref94` (Polenta GitHub repository) --- verified via `WebFetch` of the
  repository page; found to cite a fabricated paraphrase title;
  **corrected** to describe it accurately as the code/data repository
  for the paper already cited as `ref5`, and a citation to it **added**
  at `ch3.tex` §3.2.1 (it was previously present in the bibliography but
  cited nowhere in the thesis body).
- No reference in `references.tex` was added or altered without an
  explicit verification attempt being made and logged (Task 4's Kazmer/
  Rosato attempt, though unsuccessful and resulting in no change, was
  logged in the same spirit).

**5. Placeholder inventory.** Re-ran the `needsdone`/`\[Insert`/`TODO`
sweep: **25**, unchanged from the count at the end of Repair Pass 1.
Task 4 did not close the §3.2.7 citation (stopped per its own
verification rule), so `README.md`'s "Needs a citable source" category
correctly remains as is --- no update needed or made.

**6. Headline-figure spot check.** Grepped for the old, wrong form
(`3.8 °C`, `within 3.8`, `78.4 -- 82.2`) and the corrected forms (`3.75
°C`, `3.750`, `78.409`, `82.159`) across `thesis_latex/` and
`papers_latex/`. **Zero stale copies of the old value found anywhere**;
all four locations that state this quantity (`appA.tex` Table A.1,
`ch3.tex` §3.2.6's table, `ch5.tex` §5.1.3's prose, `ch5.tex` §5.3.6's
table) are now mutually consistent at full JSON precision or the
correctly-rounded 3.75/3.750.

**Files touched in this final pass:** none beyond what Tasks 1--11
already touched; this section is verification only.

---

# Repair Pass 3

Fourth pass, closing the residual set found in the recheck that followed
Repair Pass 2, most of which are consequences of that pass's own Task 6
split — the melt/mold material now lives in five places (`ch3.tex`
§3.2.7, `ch4.tex` §4.3.1/§4.3.2/§4.8.8, `ch5.tex` §5.1.4, `appA.tex`
§A.3) and had not yet been read end-to-end as one argument. Same rules
as before: never invent a number, no computed result changes, no
softening, log-and-stop if a task's premise doesn't hold, commit per
task, verify with a 2-pass compile that must hold multiply-defined
labels at zero.

---

## Task 1 — Correct the card misattribution in §5.1.4

**Status: done.**

**Verified before editing.** Read `free_text_responses.csv` directly
rather than trusting §4.8.8's rendering. Card **C5** (`uid` column)
responses: P01 (`card_position` 1) — "zdx plast. Time , melt temp ,
time to fill"; P08 (`card_position` 11) — "plast. Time (inc.), time to
fill (dec.), mold temp.(dec.), melt temp (inc.), there is a conflict in
suggestion as before"; P11 (`card_position` 11) — "mold temp, melt
temp." Card **U2** responses: P08 (`card_position` 1) — "melt & mold
temp and cycle time are out of reson range"; P11 (`card_position` 1) —
"the melt temp and mold temp dosent make sense." The directional
statement ("mold temp.(dec.), melt temp (inc.)") is P08's, on card C5.
Neither U2 response states a direction. The premise holds exactly as
the brief described: the CSV shows no directional response on U2 that
§4.8.8 omitted.

**Fix.** `ch5.tex` §5.1.4: reassigned the directional claim to C5 and
left U2 as the implausibility challenge, per the brief's proposed
wording.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 226 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch5.tex`, `thesis_latex/main.pdf`.

---

## Task 2 — Check §5.1.3's forward pointer to the mechanism section

**Status: done.**

**§5.2 subsection list, resolved from `main.aux`:** 5.2 The Circularity
Problem (section) — 5.2.1 Why Self-Validated Counterfactuals Overstate
Resolution — 5.2.2 Why the Ablation Comparison Generalises the Finding
— 5.2.3 Implications for XAI Practice in Manufacturing — 5.2.4 What a
Defensible Validation Protocol Would Require — 5.2.5 Recipes as
Hypotheses: the Practical Payload.

**Confirmed:** §5.2.1 is the setpoint-versus-measured-outcome mechanism
section (its content is the search-terminates-when-the-champion-is-
satisfied argument, and `appG.tex` independently corroborates this,
describing "the proposal in §5.2.1 that the setpoint-versus-measured-
outcome distinction may contribute to the observed validation gap").
§5.2.2 is the ablation-generality argument, as the brief stated.

**Tree-wide sweep of every `5\.2\.[0-9]` hit against the resolved list**
(`appG.tex`, `appF.tex`, `ch3.tex`, `ch4.tex`, `ch5.tex`, `ch6.tex` — 19
distinct hits, each read in full context, not just the matched
fragment). **Two errors found, both fixed:**
- `ch5.tex` §5.1.3's own closing sentence: "§5.2.2 argues that it is
  part of the explanation for the central finding" → **§5.2.1**
  (confirmed the target: the setpoint/measured-outcome distinction, not
  the ablation comparison).
- `ch4.tex` §4.8.5 (Explanation, Trust and Adoption subsection): "§5.2.4
  develops the resulting position: counterfactual recipes should be
  presented to operators as hypotheses for evaluation" → **§5.2.5**
  (§5.2.4 is the four-level validation-protocol taxonomy; the "hypothesis
  for operator evaluation, not a verified corrective action" quote is
  §5.2.5's own boxed statement, verified by reading both subsections in
  full).
All other 17 hits (§5.2.1, §5.2.2, §5.2.3, §5.2.4, §5.2.5 variously) were
individually checked against their referent's actual content and are
correct.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 226 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch5.tex`,
`thesis_latex/chapters/ch4.tex`, `thesis_latex/main.pdf`.

---

## Task 3 — Declare that the expert cards displayed force in newtons

**Status: done.**

**Verified before editing.** `Expert_Evaluation_assets/expert_evaluation/data/case_pool.json`:
every `SKx -- Closing force` and `SKs -- Clamping force peak value`
field across all twelve cards carries `"unit": "N"` (checked every
occurrence, not a sample). Grepped `free_text_responses.csv` for
`force|kN|N|clamp|closing|unit` (case-insensitive): **one hit** — P08's
Q2 response, "mold temp, plast time, \textbf{clamping force}, screw
position, time to fill." Q2 (per `docs/protocol.md` §6.3.5 and
`appC.tex` §C.7) asks what parameters or process knowledge the
participant felt the system was missing — confirmed against the pattern
of every other participant's Q2 answer (all are parameter-name lists,
not unit/magnitude commentary). This is a scope comment, not a comment
on force units or magnitude; the required negative ("no participant
commented on force units or magnitude") is true and was checked, not
assumed.

**Fix.** Added a paragraph to the "Card provenance and a correction made
before analysis" paragraph in `ch4.tex` §4.8.2, stating: the two force
channels were displayed in newtons (cited to `case_pool.json`'s `unit`
field); this doesn't affect any C1--C6 rating because those items
concern direction/parameter choice/relative size, not absolute units;
and the one force-related free-text mention is a scope comment, not a
units comment, quoted and correctly characterised.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 226 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch4.tex`, `thesis_latex/main.pdf`.

---

## Task 4 — Reconcile the printed units with the artefact that marks them unverified

**Status: done.**

**Count confirmed.** `thesis_assets/data/feature_specification.json`:
**8** of 13 parameters carry `"unit": "UNVERIFIED"` — closing force,
clamping force peak, both torque channels (peak and mean), back
pressure, injection pressure, screw position, and shot volume. The
remaining **5** carry a real unit string (melt temperature and mold
temperature: `degC`; filling time, plasticizing time, cycle time: `s`).
Matches the brief's count exactly.

**Fix.**
- `appA.tex` Table A.1: added a general note immediately after the
  existing `† See the unit-convention note in §A.3.` line, stating that
  all thirteen units are reproduced as published by the source and none
  has been verified against the machine's controller documentation,
  naming the eight `UNVERIFIED` parameters and citing the JSON field
  directly.
- `ch3.tex` §3.2.6: added a clause to the corroboration sentence
  distinguishing "not verified" from "not requiring interpretation":
  "...all taken in the units the source states, none of which has been
  verified against controller documentation (§A.3), but none of which
  requires the interpretive step the force channels do."
- `feature_specification.json` itself: **not touched**, per the task's
  explicit instruction.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 227 pages (+1, from the added
table note — accounted for).

**Files touched:** `thesis_latex/chapters/ch3.tex`,
`thesis_latex/appendices/appA.tex`, `thesis_latex/main.pdf`.

---

## Task 5 — Remove the duplicate subsection title

**Status: done.**

**Verified before editing.** `ch3.tex` §3.2.7 and `ch5.tex` §5.1.4 both
titled "A Channel That Resists Physical Interpretation," confirmed by
grep. Searched for `\ref`, `\autoref`, `\cref`, `\hyperlink` consumers
of the bare `ch3.tex` label `a-channel-that-resists-physical-
interpretation` (the `ch5.tex` copy already carries the Pass 2
`-discussion` suffix and is a distinct label): **zero consumers found**
— safe to rename.

**Fix.** Retitled `ch3.tex` §3.2.7 to **"The Melt and Mold Temperature
Channels as Recorded"** (matching what the section now contains after
Pass 2's split: recorded values and the provenance flag, not the
finding), and renamed its `\hypertarget`/`\label` to
`the-melt-and-mold-temperature-channels-as-recorded`. `ch5.tex` §5.1.4's
title left unchanged. Grepped for the retired title string tree-wide
afterward: only the `ch5.tex` occurrence remains, as intended.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, **0 multiply-defined labels (confirmed still zero after the
rename)**, 227 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch3.tex`, `thesis_latex/main.pdf`.

---

## Task 6 — Check §5.1.4's pointer to the free-text record

**Status: done.**

**Verified before editing.** Read `appC.tex` in full: one chapter,
"Expert Evaluation Questionnaire Instrument," containing item wording,
response scales, and the consent form — no participant responses
anywhere in it. `ch3.tex` §3.9.6 and `ch4.tex` §4.8.1/§4.8.2 both
independently describe Appendix C the same way ("the full instrument is
reproduced in Appendix C," "the full item wording is in Appendix C").
Confirmed: the free-text responses live only in
`Expert_Evaluation_assets/expert_evaluation/analysis/free_text_responses.csv`,
not in Appendix C. Grepped `free.text`, `free-text`, and `Appendix C`
across `ch4.tex`, `ch5.tex`, `appD.tex`: **only one location** makes the
false claim — `ch5.tex` §5.1.4's "The full free-text record is in
Appendix C." No other section repeats it.

**Fix.** Corrected the sentence to point at what is true: the theme is
reported in §4.8.8, and the complete record is the CSV artefact (cited
by path, in the same style as this pass's other artefact citations),
with a parenthetical clarifying what Appendix C actually reproduces.

**Recommendation logged, not acted on, per the task's explicit
instruction.** If the complete free-text record is not reproduced
anywhere in the thesis, three chapters (`ch4.tex`, `ch5.tex`,
`appA.tex`) now quote selectively from a record the examiner cannot
see. A short appendix table of all 53 responses (participant, card,
verbatim text) would close this and is consistent with the verbatim-
quotation policy Pass 2's Task 8 adopted. **Not implemented.** This is
the author's call.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 227 pages (unchanged).

**Files touched:** `thesis_latex/chapters/ch5.tex`, `thesis_latex/main.pdf`.

---

## Task 7 — Check §5.1.4's forward promise to §5.3.6

**Status: done.**

**Verified before editing.** Read `ch5.tex` §5.3.6 in full. It
establishes the substance §5.1.4 promises — the counterfactual search
has no representation of what an operator can set, accept, or the
difference between them, illustrated by the cycle-time-below-resolution
and plasticising-time-beyond-tolerance cases — but nowhere names this
as a third condition on validity alongside model endorsement and
independent corroboration. Option **(b)** applies: the substance is
there, the framing is not.

**Fix.** Added one sentence to §5.3.6, immediately after the paragraph
establishing the search's blindness to settable increments and
practical tolerance, explicitly naming it as the third condition §5.1.4
promised, alongside model endorsement and independent corroboration.
The Pass 2 material (magnitudes, examples, quotations) is unchanged;
only the closing frame was added.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 226 pages (-1; ordinary reflow
from one added sentence, no content lost — cross-checked against the
diff).

**Files touched:** `thesis_latex/chapters/ch5.tex`, `thesis_latex/main.pdf`.

---

## Task 8 — Resolve the Kazmer/Rosato provenance question

**Status: no change to the placeholder — logged as required by the
task's own "if no" branch.**

**Step 1 — every citation of `ref2` and `ref3`, located.** Both appear
exactly twice, both in `ch2.tex`, always cited together:
- §2.2.1 (Process Fundamentals): "...which makes the process highly
  efficient for mass production of dimensionally consistent parts
  {[}2{]}, {[}3{]}" — supports the general five-stage cyclic-process
  description and a general cycle-time claim.
- §2.2.2 (Table 2.1, common defects): "...synthesised from established
  process and mold-design references {[}2{]}, {[}3{]}, {[}4{]}" —
  supports the defect-taxonomy table.
No citation of either reference anywhere concerns PMMA/polycarbonate
processing-temperature windows.

**Step 2 — has either work actually been consulted, stated plainly.**
**No.** Searched this project's own history for any record of either
book's actual pages having been opened. Found only: Repair Pass 1's
Task 14 and Repair Pass 2's Task 9 checked the *bibliography entries'*
title spelling ("Mold," "Molding," internally consistent with each
paper's real title) — not the cited content. Repair Pass 2's Task 4 and
this task's own two fresh `WebSearch` attempts (targeting Rosato's PMMA
processing table and Kazmer's polycarbonate processing window
specifically) surfaced only third-party vendor guides and a UMass
Lowell faculty page — never the books' own pages. No artefact in this
project constitutes evidence that either book has been opened.

**Step 4 applies (not step 3): do not close the placeholder.** The
`\needsdone{}` in `ch5.tex` §5.1.4 is left in place. **Finding logged
per the task's instruction:** the two existing `ch2.tex` citations of
`ref2`/`ref3` are flagged for the author's pre-submission attention —
not because either claim is likely wrong (both are standard textbook-
level injection-molding material of the kind these books do cover), but
because neither has been confirmed against the actual source, in a
thesis whose own Appendix G documents a prior citation-fabrication
incident.

**Fix.** `README.md`: (a) corrected the existing PMMA/PC placeholder
entry's stale location (`ch3.tex` §3.2.7 → `ch5.tex` §5.1.4, reflecting
Pass 2 Task 6's move) and added a note recording both closure attempts;
(b) added a new entry flagging the two existing `ref2`/`ref3` citations
in `ch2.tex` as unverified against source, for the author's attention
before submission. **No change to any `.tex` file, `references.tex`, or
the `\needsdone{}` placeholder.**

**Verification.** 2-pass XeLaTeX (no `.tex` content changed; run to
confirm no regression), exit 0, 0 fatal errors, 0 undefined references,
0 multiply-defined labels, 226 pages (unchanged from Task 7).

**Files touched:** `thesis_latex/README.md`, `thesis_latex/main.pdf`
(recompiled, content-identical).

---

## Task 9 — Remove the redundant approximate range in §A.3

**Status: done.**

**Verified before editing.** `appA.tex` §A.3's force paragraph opened
"stated in newtons and recorded at approximately 900--950" and, two
sentences later, gave the exact range as 877--947 — the approximation
not only redundant but wrong at the low end (900 vs.\ the real 877).

**Fix.** Deleted "and recorded at approximately 900--950," replaced
with "recorded between 877 and 947" at first mention, and removed the
now-redundant repetition of "(877--947)" at second mention. The exact
range, sourced from `feature_specification.json` (already verified in
earlier passes), is now stated exactly once.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 225 pages (-1; ordinary reflow
from the shortened sentence).

**Files touched:** `thesis_latex/appendices/appA.tex`, `thesis_latex/main.pdf`.

---

## Task 10 — Read the melt/mold argument end-to-end as one chain

**Status: done — read-only verification, no changes.**

Read all five passages in document order after Tasks 1--9: `ch3.tex`
§3.2.7 (retitled by Task 5), `ch4.tex` §4.3.1, §4.3.2 and §4.8.8,
`ch5.tex` §5.1.4, and `appA.tex` §A.3. The chain reads correctly end to
end. §3.2.7 now states only the recorded values (25.6 °C mean
differential, computed from the 106.9 °C / 81.3 °C means) and the
provenance flag, deferring the argument to §5.1.4 by name rather than
restating it; §5.1.4 carries the full argument and does not re-derive
values §3.2.7 already gave, only cites back to them. Every value
traces to exactly one computing home with a live source: the 25.6 °C
differential and the recorded ranges to `ch3.tex` §3.2.7 (from
`feature_specification.json`); the 73.3 °C spread and 3.750 °C mold
range to the §5.3.6 table (same source, full precision 73.285/3.750);
the eighth-of-thirteen SHAP rank to `ch4.tex` §4.3.1's Table 4.8, which
independently and directly shows melt temperature at rank 8 (this was
checked as a suspected error — the "§4.3.1" citation looked at first
like it might belong to §4.3.2's Relief/ANOVA-comparison restatement of
the same figure instead, but Table 4.8 in §4.3.1 itself lists melt
temperature at rank 8 with its own SHAP value, so §4.3.1 is the correct
primary source and §4.3.2's later restatement of the same number, in
service of a different point about univariate filters missing
interaction effects, is not a duplication); and the three-participants
count to the sub-study data, independently re-verified against the CSV
in Task 1 and consistent everywhere it is stated (`ch5.tex` §5.1.4,
`ch4.tex` §4.8.8, `appA.tex` §A.3). All three lines of evidence
(processing window, internal spread, expert corroboration) remain
present and distinct in §5.1.4, in that order. The "what is not
claimed" qualification sits after all three lines of evidence and
before the "what is claimed" conclusion, as it should. Every
cross-reference among the five passages resolves correctly against
`main.aux` (independently reconfirmed in the Final Verification Pass
below). Nothing in Chapter 3 reads as a finding: §3.2.7's own language
is "recorded here as a data-provenance observation," and the argument
proper — implausibility, evidence, consequence — appears only in
Chapter 5. No seam shows.

**Files touched:** none.

---

## Final Verification Pass

**1. Compile.** 2-pass XeLaTeX: exit 0, 0 fatal errors, 0 undefined
references, **0 multiply-defined labels**, **225 pages**. Net change
from Repair Pass 2's ending 227: +1 (Task 4's table note), +0 (Task 5,
6, rename/pointer fixes only), -1 (Task 7's added sentence caused a
reflow), +0 (Task 8, no content change), -1 (Task 9's shortened
sentence) — net -2 from 227, landing at 225; all deltas are ordinary
text-reflow, none represents lost or duplicated content, and each was
individually confirmed against its own task's diff.

**2. Cross-reference sweep.** Resolved §3.2.x, §4.8.x, §5.1.x, §5.2.x
and §5.3.x subsection lists from `main.aux` and checked every tree-wide
hit against them (individually re-read in full context, not matched
fragments): §3.2.x --- 15 hits, all correct. §4.8.x --- 15 hits, all
correct. §5.1.x --- 15 hits, all correct (including `ch4.tex` §4.8.8's
`§5.1.4` and `§5.1.3` references, and `ch6.tex` F9's `§5.1.5`, carried
over correctly from Pass 2). §5.2.x --- 19 hits; **2 corrected by Task
2**, 17 already correct. §5.3.x --- 14 hits, all correct. **Total: 78
hits checked, 2 pre-existing errors found and fixed (both in Task 2),
0 remaining.**

**3. Quotation reconciliation.** Every attributed participant quotation
in `thesis_latex/` (8 found, via `--- P[0-9]{2}` pattern in `ch4.tex`
and `ch5.tex`) matches `free_text_responses.csv` character for
character (modulo the CSV-export comma-spacing artefact Pass 2's Task 8
explicitly declined to treat as a wording error), and each is now
attributed to the correct card: the two `ch4.tex` §4.8.8 quote blocks
(three C5 quotes, two U2 quotes) and `ch5.tex` §5.1.4's paraphrased
card attribution (Task 1's fix) all checked directly against the CSV's
`uid` column. The three `ch5.tex` §5.3.6 plasticising-time quotes and
the two `ch5.tex` §5.5.3 feature-set quotes carry no card claim to
verify and match the CSV text exactly. Task 1's card-attribution fix is
confirmed correct and is now the only place in the thesis that makes a
directional claim about which card said what.

**4. Unit consistency.** Every printed unit in `ch3.tex` Table 3.2 and
`appA.tex` Table A.1 checked against `feature_specification.json`:
all thirteen match, the two force rows carry the dagger note, and (new
in this pass) Table A.1 carries the general note added by Task 4
stating that none of the thirteen has been verified against controller
documentation, naming the eight `UNVERIFIED` parameters explicitly.

**5. Citation integrity.** No entry in `references.tex` was added or
altered in this pass. `ref2` and `ref3` were investigated (Task 8) and
found to rest, for both of their existing citations, on content that
has never been verified against the source books — **this is reported
here as an open item for the author's pre-submission attention, not as
a resolved finding.** No other reference was touched.

**6. Placeholder inventory.** Re-ran the `needsdone`/`\[Insert`/`TODO`
sweep: **25**, unchanged from the count at the end of Repair Pass 1 and
Repair Pass 2. `README.md` updated per Task 8: the existing PMMA/PC
placeholder entry's location corrected to `ch5.tex` §5.1.4, and a new
entry added flagging `ref2`/`ref3`'s existing citations for
verification — the placeholder count itself is unchanged because
neither addition is a new placeholder in the thesis text.

**Files touched in this final pass:** none beyond what Tasks 1--10
already touched; this section is verification only.

---

# ROC/AUC Additions (Chapter 4 / Chapter 5)

New analysis, not error remediation: a binary non-conformance ROC/AUC
characterisation for the champion Random Forest and the independent MLP
verifier, added to close the gap the discussion chapter previously
conceded ("this thesis has not characterised" the escape/false-alarm
exchange rate). Eight tasks; Task 0 discovery-only, Task 6 deferred
pending author confirmation per its own instruction.

**Tasks attempted:** 0, 1, 2, 3, 4, 5a, 5b, 6 (deferred), 7. All
attempted tasks except 6 were completed; no task was abandoned.

**Abort conditions:** none fired. Condition A (accuracy 0.9381), B
(class counts 74/82/62/73), and C (non-conformance precision 0.9329,
recall 0.9456) all reproduced exactly on first run of
`scripts/compute_roc_analysis.py` against the existing champion
checkpoint and test split.

**AUC values obtained** (`thesis_assets/data/roc_analysis.json`):
- Classifier: ROC-AUC **0.9644**, 95% bootstrap CI [0.9392, 0.9860]
  (2,000 resamples), average precision **0.9447**.
- Verifier: ROC-AUC **0.8697**, 95% CI [0.8248, 0.9102], average
  precision **0.8577**; held-out four-class argmax accuracy **0.8591**.

**Deployed operating point vs. the ROC curve:**
- Classifier: FPR 0.0694, TPR 0.9456 (8 escapes, 10 false alarms) ---
  **below** the curve, which reaches TPR 0.9524 (7 escapes) at the same
  FPR. Reported plainly in `ch4.tex` and `ch5.tex` per the brief's
  no-softening rule: a fixed threshold on the non-conformance score
  would resolve one more escape than the deployed four-class argmax
  rule, at no additional false-alarm cost, on this test split.
- Verifier: FPR 0.125, TPR 0.8435 (23 escapes, 18 false alarms) ---
  **above** its own curve (curve reaches TPR 0.8027 at that FPR). The
  verifier's argmax rule is not compared against a swept θ because none
  is applied to it in deployment (see Task 0 finding below); its own
  argmax point is plotted as the honest analogue.

**Task 0 findings that shaped every downstream task:**
1. **The MLP verifier has no persisted checkpoint anywhere in this
   repository.** `src/counterfactual_rca.py` and `src/greedy_rca.py`
   both construct it fresh every run (`MLPClassifier(hidden_layer_sizes=
   (100,50), max_iter=1000, random_state=7, early_stopping=True,
   n_iter_no_change=20)`, fit on `X_train.csv`/`y_train.csv`).
   `scripts/compute_roc_analysis.py` reproduces it identically rather
   than loading a file that doesn't exist; verified bit-for-bit
   deterministic across two independent process runs (identical train
   accuracy, identical `coefs_[0].sum()`) before treating this as
   acceptable under the "do not retrain" rule.
2. **The task brief's cited verifier accuracy, "0.9210," does not exist
   anywhere in the thesis** (grepped in full). What exists (`ch3.tex`,
   `ch4.tex` §4.5.1) is "0.9218 cross-validation mean / 0.8931
   validation accuracy... in Table 4.3" --- but that number belongs to
   `src/model_factory.py`'s six-algorithm-selection MLP candidate
   (`random_state=42, max_iter=500`), a **different trained instance**
   from the actual verifier (`random_state=7, max_iter=1000,
   early_stopping=True`). Measured directly, the real verifier's own
   train accuracy is 0.8678, materially different from 0.9218. Task 5a
   cites only the newly measured, correctly-sourced figures for this
   specific instance, with a one-clause disambiguator, rather than
   repeating an unverifiable number or silently reusing the mismatched
   one.
3. **θ = 0.55 (`CONFIDENCE_THRESHOLD`) is not applied to the verifier at
   all.** It is applied to the champion's `P(Acceptable)+P(Target)`
   during counterfactual search termination
   (`src/counterfactual_rca.py`). The verifier's confirmation rule is a
   hard argmax (`validator.predict()`), confirmed both in code and in
   the thesis's own text (`ch3.tex`, "The Independent MLP Verifier":
   "validator\_ok is true if and only if the verifier's own predicted
   class falls in {Acceptable, Target}"). Per the brief's own
   contingency for this finding, `theta_points` is empty and
   `default_theta` is null in the artefact, and Panel (b) of the figure
   omits θ markings entirely, plotting the verifier's own argmax
   operating point instead.
4. Inserting the new subsection immediately after §4.2.4 makes it
   §4.2.5 and pushes "Comparison with the Reference Benchmark" to
   §4.2.6, cascading to 8 existing hardcoded references
   (`ch1.tex`, `ch3.tex` ×3, `ch5.tex`, `appB.tex`, `appD.tex` ×2), all
   found by a tree-wide `4\.2\.[0-9]` grep before editing and corrected
   in Task 7's verification pass. Table numbering was **not** disturbed
   by the same insertion: this document's table numbers auto-increment
   via LaTeX's own counter and are referenced elsewhere by name-only
   `\label`s, so inserting a new `\begin{table}` float for the
   threshold sweep would have silently bumped every one of Tables
   4.7--4.26 without any of their many existing hardcoded prose mentions
   ("Table 4.16", "Table 4.19", "Table 4.24", ...) auto-updating ---
   exactly the kind of large, error-prone blast radius the brief's own
   Task 3 explicitly permits avoiding ("or its three most
   decision-relevant rows in prose"). That option was taken: the
   threshold sweep is reported as three rows in prose plus a citation to
   `tbl_ch4_threshold_tradeoff.csv`/`.md`, and no existing table number
   changed (`tab:4-4` still renders "Table 4.4", `tab:4-7` still renders
   "Table 4.7", confirmed in `main.aux` after the final compile).
5. Figures in this document have no hardcoded "Figure 4.X" prose
   mentions anywhere (all cross-references are by name/description), so
   the new figure required no equivalent sweep.
6. `thesis_latex/figures/ch4/` is a manually-maintained mirror of
   `thesis_assets/figures/ch4/`, not read directly by the LaTeX build
   from the latter path and not synced by any script in this repository
   (`build_thesis_assets.sh` writes only under `thesis_assets/`). The
   first compile attempt failed (`! Unable to load picture or PDF file`)
   until the two new files were copied across by hand, matching the
   existing 1:1 file-list mirror exactly (diffed before and after).

**Files touched:**
- `scripts/compute_roc_analysis.py` (new).
- `scripts/generate_thesis_figures.py` (`fig_ch4_roc_curves`, registered in `main()`).
- `scripts/export_thesis_tables.py` (`tbl_ch4_threshold_tradeoff`, registered in `main()`).
- `thesis_assets/data/roc_analysis.json` (new artefact).
- `thesis_assets/tables/{csv,markdown}/tbl_ch4_threshold_tradeoff.{csv,md}` (new).
- `thesis_assets/figures/ch4/fig_ch4_roc_curves.{pdf,png}` and the same two files copied into `thesis_latex/figures/ch4/`.
- `thesis_latex/chapters/ch4.tex` (new §4.2.5 subsection; 8-location §4.2.5→§4.2.6 sweep already counted separately above).
- `thesis_latex/chapters/ch3.tex` (§3.6.6 verifier competence sentence; §3.9.1 ROC-panel-omission sentence; one §4.2.5→§4.2.6 reference update, ×3 total in this file).
- `thesis_latex/chapters/ch5.tex` (§5.1.5 reconciliation rewrite; one §4.2.5→§4.2.6 reference update).
- `thesis_latex/chapters/ch1.tex`, `thesis_latex/appendices/appB.tex` (one §4.2.5→§4.2.6 reference update each).
- `thesis_latex/appendices/appD.tex` (two §4.2.5→§4.2.6 updates; two new artefact-manifest rows for the new figure and table, keeping the manifest complete).
- `thesis_latex/main.pdf` (recompiled).

**Task 6 update:** the proposed diff was reported to the author as
required, held unapplied pending confirmation, and then applied on
explicit author confirmation. `papers_latex/paper2.tex` now carries the
classifier ROC-AUC (0.9644, 95% CI [0.9392, 0.9860]) alongside the
existing 93.81% headline accuracy sentence, and the verifier's held-out
accuracy (0.8591) and ROC-AUC (0.8697, 95% CI [0.8248, 0.9102])
alongside the existing "On the verifier's competence" sentence, exactly
as proposed. Recompiled standalone (`xelatex paper2.tex`, 2 passes):
exit 0, 0 fatal errors, 0 undefined references, 16 pages (unchanged).

**Not touched:** `Expert_Evaluation_assets/`; any evaluation,
replication, or figure script other than the two named above; no
existing model or split was retrained or regenerated (the classifier
was loaded read-only; the verifier's deterministic reconstruction is
explained in finding 1 above).

**Build verification (Task 7).** 2-pass XeLaTeX: exit 0, 0 fatal
errors, 0 undefined references, 0 multiply-defined labels. `fig:ch4-roc`
resolves to Figure 4.3. The new §4.2.5 subsection resolves correctly and
"Comparison with the Reference Benchmark" resolves to §4.2.6 as
expected. The §5.1.5 cross-reference to §4.2.5 and `fig:ch4-roc` both
resolve. Existing table numbers (`tab:4-4`, `tab:4-7`, and all others)
confirmed unchanged in `main.aux`. **Number audit:** every numeric
literal introduced in Tasks 3--5 (0.9644, 0.9392, 0.9860, 0.9447,
0.0694, 0.9456, 0.9524, 8, 10, 7, 11, 0.8591, 0.8697, 0.8248, 0.9102,
0.9329) was grepped against `roc_analysis.json` and found present;
none required removal. **Page count:** 225 → **229** (+4), consistent
with one new subsection carrying a two-panel full-width figure (ch4),
one new paragraph each in ch3's two insertion points, and the ch5.tex
§5.1.5 rewrite (comparable length to the passage it replaced).

---

# Appendix F Screenshots — First Batch

14 screenshots supplied in `thesis_assets/figures/appendix/
appendixF_screenshots/`, checked one by one against `appF.tex`'s own
per-figure content requirements (and the matching checklist in
`thesis_assets/figures/appendix/README.md`) before placement, rather
than inserted on filename match alone.

**Placed (5 of 8):**
- **F.2 XAI Lab** ← `AppendixF_03_XAILab_populated.png`. Shows SHAP and
  LIME for the same cycle in one frame, as required.
- **F.3 RCA Investigator** ← `AppendixF_04_RCAInvestigator_populated.png`.
  Repair recipe, tier indicator, and validator badge all visible. Caption
  corrected to state plainly that this cycle's badge reads *Unconfirmed*
  (cited to §4.5.1's 131/140 figure) rather than *Confirmed*, since the
  spec's primary ask is that the badge be visible in some state, not
  that it read confirmed --- the confirmed-state capture remains a
  "suggested additional" item.
- **F.4 Digital Twin** ← `AppendixF_05_DigitalTwin_live_Operator.png`.
  Live simulation, OEE score with its three components, cycle stream.
  Caption's "OEE gauge" corrected to "OEE score" --- the page shows the
  metric as text, not a radial gauge widget.
- **F.6 ISO 9001 Dashboard** ← `AppendixF_07_ISO9001Dashboard_QualityManager.png`.
  Cp/Cpk per parameter, first-pass yield and defect-rate header stats
  visible together.
- **F.8 Cycle History** ← `AppendixF_09b_CycleHistory_CycleLog.png`
  (the Cycle Log tab specifically, not the Overview Charts or Manage
  tabs also supplied). All required columns present. Caption corrected
  to note honestly that all three logged rows share the same
  Tier-1/unconfirmed disposition, so the Validator column's role in
  distinguishing corroborated from uncorroborated advice is present in
  the schema but not illustrated by contrast in this instance.

Each was copied to `thesis_assets/figures/appendix/fig_appendix_<slug>.png`
per the naming convention `appF.tex` itself specifies, and mirrored to
`thesis_latex/figures/appendix/` (a manually-maintained copy the LaTeX
build reads from directly, per the earlier ROC-figure finding that this
mirror is not synced by any script). `appF.tex`'s five `\needsdone{}`
placeholders were replaced with the images; the other three are
untouched pending the finding below.

**Not placed --- content does not satisfy the figure's own
requirement, flagged rather than forced (3 of 8):**
- **F.1 Model Forge** needs "the six-algorithm training and comparison
  view... cross-validation mean and standard deviation for all six
  candidates." `AppendixF_02_ModelForge.png` is on the **Confusion
  Matrix** tab of that page, not the **Experiment History** tab (visible
  in the same screenshot's own tab bar) where the six-algorithm
  comparison actually lives.
- **F.5 Smart Reports** needs "a generated shift report... so that the
  corrective adjustments and the verification status appear in the
  narrative." `AppendixF_06_SmartReports_populated_QualityManager.png`
  shows `OFFLINE REPORT ✅ System Optimal (95.0% Health). No actions
  needed.` --- a fallback message (the LLM call did not run or was not
  configured), not the generated narrative the figure exists to
  evidence, and its content (`No actions needed`) is not even
  consistent with the Tier 1 / 5-adjustments / Unconfirmed status shown
  in the same screenshot's Live Diagnostics panel above it.
- **F.7 Drift Monitor** needs "a triggered PSI alert... produced using
  the synthetic drift-injection control... at a shift of at least 1σ."
  `AppendixF_08_DriftMonitor.png` shows the baseline state --- `Overall
  Status: STABLE`, `Critical Features: 0` --- with the synthetic
  drift-injection sidebar control visible but not used.

`AppendixF_01_Home_Dashboard.png` was also supplied but has no
corresponding section in `appF.tex` (the appendix documents eight
specific module pages, not the landing dashboard); not placed anywhere.
`AppendixF_03/04/05/06_..._default...png` and
`AppendixF_09/09c_CycleHistory_...png` were superseded by the populated/
live/Cycle-Log variants above and are otherwise unused.

**Files touched:** `thesis_latex/appendices/appF.tex`;
`thesis_assets/figures/appendix/fig_appendix_{xai_lab,rca_investigator,
digital_twin,iso9001_dashboard,cycle_history}.png` (new, copied from the
supplied screenshots); the same five mirrored into
`thesis_latex/figures/appendix/`; `thesis_latex/main.pdf` (recompiled).

**Verification.** 2-pass XeLaTeX: exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 233 pages (+4 from the five
inserted screenshots). All five renders checked visually at the correct
page (F.1--F.9 fall on printed pages 201--206): legible, correctly
sized, no overflow, `\needsdone{}` placeholders for F.1/F.5/F.7 still
render their yellow-highlighted pending marker.

**Status:** superseded by the follow-up entry below --- the author
chose to place the remaining three as-is with honest captions rather
than retake them.

---

# Appendix F Screenshots — Remaining Three, Placed As-Is

Per author instruction, the three screenshots flagged above as not
satisfying their figure's stated requirement were placed anyway,
with the caption for each rewritten to describe accurately what the
capture actually shows rather than what the original instruction asked
for. No image was retaken.

- **F.1 Model Forge** ← `AppendixF_02_ModelForge.png`. Caption now
  states plainly that this is the **Confusion Matrix** tab, not
  the six-algorithm comparison (**Experiment History** tab, same
  page, visible in the tab bar but not captured), while noting what the
  capture does show: the champion named and its headline validation
  figures.
- **F.5 Smart Reports** ← `AppendixF_06_SmartReports_populated_QualityManager.png`.
  Caption states plainly that the report panel is the **offline
  fallback path** ("OFFLINE REPORT --- System Optimal (95.0% Health).
  No actions needed."), not a Llama-3/Groq-generated narrative, and
  flags that this fallback text is itself inconsistent with the
  Tier-1/5-adjustment/unconfirmed diagnostics shown one panel to its
  left in the same screenshot. States the requirement is only testable
  with a reachable LLM path (Groq API key configured), which it was not
  at capture time.
- **F.7 Drift Monitor** ← `AppendixF_08_DriftMonitor.png`. Caption
  states plainly this is the **baseline state**, not a triggered
  alert --- the synthetic drift-injection control is visible but unused
  --- and quotes the baseline note in full since it happens to evidence
  exactly the "near-zero PSI is expected, not a sign of a deficient
  detector" framing this appendix argues the interface should carry.
  Additionally flags, as an open question rather than resolving it, that
  the page reports 2 Concept Drift Alarms alongside a "STABLE" / 0
  critical / 0 moderate PSI summary and an "All feature distributions
  are stable" banner --- the Page-Hinkley and PSI detectors are
  evidently answering different questions and can disagree without
  contradiction, but neither the page nor the thesis explains why.

All eight screenshots copied to `thesis_assets/figures/appendix/
fig_appendix_<slug>.png` and mirrored to `thesis_latex/figures/appendix/`
per the established convention.

**Verification.** 2-pass XeLaTeX: exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 234 pages (+1 from the prior
233). All three new pages visually checked at their correct location
(printed pages 201, 204, 206): legible, correctly sized, no overflow.
**Placeholder inventory:** `needsdone`/`\[Insert`/`TODO` sweep now
returns **17**, down from 25 at the start of this thesis's
remediation history (25 → 17 = the 8 Appendix F screenshots, all now
closed).

**Status:** Appendix F complete --- all eight figures placed. The three
flagged mismatches (F.1, F.5, F.7) are closed as accurately-captioned
records of the application's actual behaviour at capture time (a
different tab selected, an LLM fallback path, and an untriggered
baseline, respectively) rather than as evidence of the originally
requested behaviour, which remains uncaptured.

---

# Citation Repair — GDP Statistic (§1.1) and PMMA/PC Processing Window (§5.1.4)

Source: "Citation Repair Prompt — Chapter 1 (§1.1) and Chapter 5
(§5.1.4)." Both tasks were independently verified against their claimed
sources before any edit was made, per this thesis's standing rule that
no citation is attached to a claim without having confirmed the source
actually states it --- the same rule Repair Pass 2's Task 4 and Repair
Pass 3's Task 8 applied to this exact PMMA/PC sentence when they left it
open rather than cite an unverified source. The incoming prompt also
assumed a `references.bib` + `\cite{key}` (biblatex) infrastructure;
this thesis uses plain `thebibliography` with `\bibitem{refN}` entries
cited as literal `{[}N{]}` text (documented in this file's own README).
Adapted accordingly: five new entries added as `ref95`--`ref99`,
continuing the existing sequence, cited by bracketed number rather than
by key.

## Task 1 — Plastics-sector GDP statistic (`ch1.tex` §1.1)

**Verified before editing.** The prompt's two PCBS URLs
(`ItemID=4522`, `ItemID=4352`) did not resolve to their claimed content
via direct fetch --- both 307-redirected to `pcbs.gov.ps`'s generic
homepage, which contains neither sector-specific establishment counts
nor a GDP-by-sector breakdown (the PCBS site appears to render this
content client-side, which a plain fetch does not execute). Direct
fetch was therefore inconclusive, not confirming. Independent web
search corroborated the exact figures via secondary indexing of the
same two PCBS releases: "243 working plastic establishments... 3,486
employed... total added value... about USD 64 million in 2019" (matching
`ItemID=4522`, PCBS's World Environment Day release) and "Industry
activities contributed 12\% of the GDP in 2021... 22\% in 1994," sourced
to the PCBS Palestinian Product National Day release of 1 Nov. 2022
(matching `ItemID=4352`). The UNEP "packaging accounts for 36\% of all
plastic produced" figure was independently corroborated by multiple
UNEP-linked sources for the *Turning off the Tap* (2023) report, and
distinguished from the different, non-matching "40\% of plastic waste"
statistic that also appears in this space (a waste-stream figure, not a
production-share figure --- confirmed not to conflate the two).

**Old text (verbatim, before replacement):**
> `\needsdone{\emph{{[}Insert here the sector's contribution to national output, with a citation to the Palestinian Central Bureau of Statistics or an equivalent published source. The research proposal on which this thesis builds stated a figure of approximately 15\% of GDP for the plastics industry; that figure is uncited and appears inconsistent with published estimates of the size of Palestinian manufacturing as a whole, and should not be reproduced without verification against a primary statistical source. A similarly uncited figure --- injection molding accounting for approximately 30\% of global plastic production --- should likewise be sourced or removed.{]}}}`

**New text:**
> The Palestinian plastics-manufacturing subsector comprised 243
> establishments employing 3,486 people, with a total value added of
> approximately USD 64 million in 2019 --- a small but structurally
> significant part of an industrial sector that contributed 12\% of
> national GDP in 2021, down from 22\% in 1994 [95], [96]. Packaging
> alone accounts for approximately 36\% of global plastic production
> [97].

**Bibliography additions:** `ref95` (PCBS, World Environment Day
release, Jun. 2023), `ref96` (PCBS, Palestinian Product National Day
release, Nov. 2022), `ref97` (UNEP, *Turning off the Tap*, 2023).

**Repo-wide search for the old figures, as instructed.** `grep -rn`
for `~15%`/`15% of GDP` and `~30%`/`30% of global plastic production`
across every `.tex` file in the repository: **zero hits**, before and
after this edit. The only prior occurrence of either string was inside
the `\needsdone{}` placeholder's own instructional text, now removed.
No other chapter, the abstract, or `papers_latex/` repeats either
figure.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 234 pages (unchanged). `[95]`,
`[96]`, `[97]` render correctly in the compiled bibliography as the
6th--8th entries after `ref94`, in sequence, with no gap or collision.

**Files touched:** `thesis_latex/chapters/ch1.tex`,
`thesis_latex/references.tex`, `thesis_latex/main.pdf`.

## Task 2 — PMMA/polycarbonate processing-window citation (`ch5.tex` §5.1.4)

**Verified before editing.** Independently corroborated via multiple
converging sources (matweb, specialchem, ulprospector,
materialdatacenter, ledil, uqgoptics) that Röhm/Evonik PLEXIGLAS® 8N
--- a general-purpose, optical-grade PMMA compound used for exactly the
class of part this thesis discusses (lenses, waveguides, luminaire
covers) --- processes at melt 220--260 °C, mold 60--90 °C. Independently
corroborated (matweb, albis, Covestro's own PDF, kingstarmold) that
Covestro Makrolon® general-purpose grades (2205 through 3107, six
distinct products) all process at melt 280--320 °C, i.e. this is a
figure that holds across the whole general-purpose family rather than
one grade's idiosyncrasy.

**A tension with the existing placeholder's own constraint, surfaced
rather than silently resolved.** The placeholder text being replaced
explicitly says: "a vendor datasheet for a specific grade must not be
cited, since the grade used in this dataset is not known," and
`README.md`'s tracking says this needs "a general polymer-processing
textbook or review reference, not a grade-specific datasheet." What is
being cited here is, literally, a grade-specific vendor datasheet. The
judgement made: PLEXIGLAS 8N and Makrolon's general-purpose family are
cited and worded as *representative* figures for a materials class,
not as an assertion about which grade this dataset's polymer actually
is, and the Makrolon figure is corroborated as consistent across six
grades rather than being one arbitrary product's outlier value. This
satisfies the underlying concern (an idiosyncratic or exotic grade
standing in for "typical") without satisfying the letter of "a
textbook, not a datasheet." Flagged here rather than decided
unilaterally as fully resolved --- if the author wants a non-vendor
general reference instead, Repair Pass 2 Task 4 and Repair Pass 3 Task
8's citation-verification method is the one to repeat against a
different candidate text.

**Old text (verbatim, before replacement):**
> "...melt processing occurs in the region of 220 to 250 °C into a mold
> held between 60 and 90 °C `\needsdone{\emph{[a general
> polymer-processing reference giving typical PMMA and polycarbonate
> processing windows is required here; a vendor datasheet for a
> specific grade must not be cited, since the grade used in this
> dataset is not known --- see §3.2.6.]}}` --- a differential of roughly
> 150 °C. Polycarbonate widens the gap further."

**New text:**
> "...representative processing windows for a general-purpose optical
> grade are 220 to 260 °C melt into a mold held between 60 and 90 °C
> [98] --- a differential of roughly 150 °C. Polycarbonate widens the
> gap further: general-purpose grades process at 280 to 320 °C melt
> [99]."

Note the melt range was corrected from the placeholder-era "220 to 250"
to "220 to 260" to match `ref98` exactly --- citing a source for a
figure the text then states differently would itself be a form of
misrepresentation. The pre-existing "roughly 150 °C" differential
estimate was left untouched (outside the task's specified span, and
still a defensible order-of-magnitude figure under the corrected
range).

**PC mold temperature --- deliberately not added.** Per the task's own
instruction, no polycarbonate mold-temperature figure was fabricated;
the Covestro product-range brochure cited (`ref99`) does not give one.
An invisible LaTeX source comment (`% TODO: ...`, not rendered in the
compiled PDF) records that a PC mold-temperature figure would need
Covestro's separate "Processing Data for the Injection Molder"
brochure, unverified at this pass.

**Bibliography additions:** `ref98` (Röhm GmbH, PLEXIGLAS® 8N technical
data sheet), `ref99` (Covestro AG, Makrolon® product range technical
data sheet).

**`ref2`/`ref3` (Kazmer/Rosato) --- confirmed untouched and not
orphaned**, per the task's explicit constraint. Neither the bibliography
entries nor their two existing citations in `ch2.tex` (§2.2.1's
five-stage process description, §2.2.2's Table 2.1 defect taxonomy)
were modified; both citations grepped as still present after this
change. They remain flagged in `README.md` as unverified against
source content, per Repair Pass 3's Task 8 finding --- this task does
not resolve or touch that finding.

**Verification.** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, 234 pages (unchanged). `[98]`
and `[99]` render correctly as the 9th and 10th entries after `ref94`.
A LaTeX-comment spacing bug was caught and fixed during this pass: an
initial draft placed `%` immediately after the citation, which (since
`%` consumes its own trailing newline) would have concatenated
"...melt [99]." directly onto "Note where..." with no intervening
space; corrected by moving the comment block's start to the following
line so the sentence-ending newline is not itself commented out.
Visually confirmed correct spacing in the compiled PDF.

**Files touched:** `thesis_latex/chapters/ch5.tex`,
`thesis_latex/references.tex`, `thesis_latex/main.pdf`.

## Placeholder inventory

`needsdone`/`\[Insert`/`TODO` sweep: **15** visible `\needsdone{}`
placeholders remain (down from 17), plus the one new invisible LaTeX
source comment from Task 2 (which is not a rendered placeholder and is
excluded from the visible count). `README.md` to be updated to reflect
this in its next regeneration.
