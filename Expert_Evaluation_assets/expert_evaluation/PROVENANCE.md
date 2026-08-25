# Provenance of the expert-evaluation results

This package computed the twelve-card expert-evaluation results **twice**. This
document names both computations precisely, states which one the thesis cites,
and corrects a description (in an earlier remediation task brief) of "three
competing provenance chains" — there are only **two** in this repository, not
three; the third named path (`data/EXPERT_EVAL_REAL_repaired.xlsx`,
`scripts/15_analyze_matched.py`, `analysis/matched_results_real.json`) does not
exist anywhere in this repository under any name or casing (checked by
`find . -iname "*EXPERT_EVAL_REAL*" -o -iname "15_analyze_matched.py" -o -iname
"matched_results_real.json"`, no result). This document reports what is
actually here rather than reconciling against a chain that isn't.

## Chain 1 — original analysis (superseded)

`data/responses.xlsx` (the twelve transcribed booklets) → `scripts/07_analyze.py`
→ `analysis/results.json`, `analysis/table_items_by_status.csv`,
`analysis/table_matched_pairs.csv`, `analysis/table_per_card.csv`.

This chain labels each card's verifier status using `verifier_status` as baked
into `data/cases_master.json` by `scripts/01_build_cases.py` — a standalone
reimplementation of the thesis's RCA engine, built before the main pipeline was
finalised, with its own independently-trained verifier (77.55% resolution,
12.28% confirmation on its own reimplementation of the test split, against the
thesis's 95.24% / 6.43%). Its output is **superseded**: the FINDINGS.md notice
explains that this is not the same verifier as the one the thesis reports
throughout (§3.6.6), so the confirmed/unconfirmed labels used in this chain's
analysis are not the labels the thesis's own verifier would assign.

## Chain 2 — reconciled analysis (what §4.8 reports)

`scripts/14_reconcile_verifier.py` retrains the thesis's own independent MLP
verifier exactly as `src/counterfactual_rca.py` specifies it, and re-scores all
twelve cards' recommended parameter vectors with it, writing
`analysis/verifier_reconciliation.csv`. **Four of twelve cards flip status**
(rows with `agree = False`: C1, U2, C5, U5 — verified directly from the CSV).
`scripts/15_reanalyze_reconciled.py` reruns the by-status and matched-pair
analysis on the corrected labels, writing `analysis/results_RECONCILED.json`,
`analysis/table_items_by_status_RECONCILED.csv`,
`analysis/table_matched_pairs_RECONCILED.csv`,
`analysis/table_per_card_RECONCILED.csv`. `scripts/16_fig_table_425_reconciled.py`
renders the C1–C5 diverging-bar figure (thesis Figure 4.16) from the reconciled
table.

**This is the chain the thesis cites.** §3.9.6, §4.8, §5.2.3, §5.4, §6.4 and
Appendix C were written against Chain 2's numbers (mean C1–C5 3.614 confirmed
/ 3.322 unconfirmed; C6 behavioural intention 70.8% / 56.9%).

## What is *not* reconciliation-sensitive

Three constructs are unaffected by which chain labels the cards, because they
do not depend on verifier status at all: the explanation-satisfaction items
(E1–E8), the trust items (T1–T7, reverse-scored), and the adoption items
(A1–A5). `fig_ch4_expert_scale_distributions` is correctly sourced from
Chain 1's `analysis/results.json` in `thesis_assets/MANIFEST.md` — this is not
an oversight; that figure does not depend on the reconciliation and there is no
`_RECONCILED` counterpart for it because none is needed.

## Cross-check against `appD.tex` and `MANIFEST.md`

Checked every expert-evaluation row in `thesis_assets/MANIFEST.md` and
`thesis_latex/appendices/appD.tex` against the two chains above:

- `fig_ch4_expert_c1c5_diverging` (Fig. 4.16) → `scripts/16_fig_table_425_reconciled.py`
  / `table_items_by_status_RECONCILED.csv` — Chain 2. Correct.
- `fig_ch4_expert_c6_behavioural` → `scripts/15_reanalyze_reconciled.py` /
  `results_RECONCILED.json` — Chain 2. Correct.
- `fig_ch4_expert_scale_distributions` → `scripts/07_analyze.py` /
  `results.json` — Chain 1, correctly, per the note above.
- `tbl_ch4_expert_items_by_status` (Table 4.25) → described in `MANIFEST.md`
  as sourced from `data/responses.xlsx` + `analysis/verifier_reconciliation.csv`.
  Verified directly: `thesis_assets/tables/csv/tbl_ch4_expert_items_by_status.csv`
  is byte-identical to `analysis/table_items_by_status_RECONCILED.csv`
  (`diff`, exit 0) and differs from the non-reconciled `table_items_by_status.csv`
  — Chain 2, correctly, though `MANIFEST.md`'s description names the
  reconciliation CSV rather than the `table_items_by_status_RECONCILED.csv`
  file that is the table's literal, direct source. Not incorrect, but less
  precise than it could be; left as is rather than editing `MANIFEST.md`
  purely for phrasing, since no wrong artefact is implied.

No row in either file points to Chain 1 where Chain 2 was intended, or vice
versa. No correction was required to `appD.tex` or `MANIFEST.md`.

## Directory path casing

Git tracks this directory as `Expert_Evaluation_assets/` (capitalised), 55
files, confirmed via `git ls-files`. Windows' case-insensitive filesystem
means `expert_evaluation_assets/` also resolves to the same files locally,
but the committed, canonical path — and the one `MANIFEST.md` correctly
uses — is the capitalised form. Use that form in new references.
