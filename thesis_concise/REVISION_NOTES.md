# Revision Notes — Concise Thesis Version

This file tracks the supervisor-revised ("concise") version of the thesis against
the long version, which remains intact at `thesis_latex/` and is tagged
`long-version-234p` in git. This document is updated as work proceeds; the
"Baseline" section below is fixed and should not be edited after Phase 0.

## Baseline (long version, before any concise-version edits)

Captured 2026-12-05, from `thesis_latex/` at commit `5a6380a` (tag
`long-version-234p`), and cross-checked by compiling the untouched copy at
`thesis_concise/` immediately after copying (identical content at that point).

**Compile result:** 2-pass XeLaTeX, exit 0, 0 fatal errors, 0 undefined
references, 0 multiply-defined labels, **234 pages**.

**Word counts** (via `texcount -brief -1`, format `text+headers+captions`; the
"Total (combined)" column sums all three — the most complete word count,
closest to the 65,000/16,100/29,700 figures quoted in the revision brief,
which likely used a slightly different counting method):

| Chapter | Text | Headers | Captions | Total (combined) |
|---|---:|---:|---:|---:|
| Ch. 1 — Introduction | 3,308 | 37 | 125 | 3,470 |
| Ch. 2 — Literature Review | 10,253 | 199 | 281 | 10,733 |
| Ch. 3 — Methodology | 14,610 | 194 | 522 | 15,326 |
| Ch. 4 — Results and Evaluation | 13,345 | 148 | 971 | 14,464 |
| Ch. 5 — Discussion | 12,062 | 132 | 306 | 12,500 |
| Ch. 6 — Conclusion and Future Work | 4,190 | 120 | 8 | 4,318 |
| **Body (Ch. 1–6) total** | **57,768** | **830** | **2,213** | **60,811** |
| Ch. 4 + Ch. 5 combined | 25,407 | 280 | 1,277 | 26,964 |

| Appendix | Text | Headers | Captions | Total (combined) |
|---|---:|---:|---:|---:|
| A — Specification of the Thirteen Process Parameters | 1,343 | 22 | 108 | 1,473 |
| B — Hyperparameter Provenance and Deviation Analysis | 1,218 | 36 | 16 | 1,270 |
| C — Expert Evaluation Questionnaire Instrument | 1,652 | 43 | 0 | 1,695 |
| D — Artefact Index | 2,166 | 41 | 49 | 2,256 |
| E — Selected Code Listings | 597 | 41 | 0 | 638 |
| F — Application Screenshots | 1,096 | 22 | 4 | 1,122 |
| G — Declaration of AI Tool Use | 2,241 | 57 | 7 | 2,305 |
| **Appendices total** | **10,313** | **262** | **184** | **10,759** |

| Front matter | Text |
|---|---:|
| Abbreviations list | 149 |
| English abstract | 391 (target for concise version: ≤350) |
| Arabic abstract (source) | 399 |
| Acknowledgements | 156 |
| Declaration | 112 |

**Figures:** 53 files under `thesis_latex/figures/` (`thesis_concise/figures/`
is an independent copy, confirmed identical at copy time via `diff -rq`, and
confirmed the two figure directories have the same file count, 53 each).

## What this baseline is for

Phase 1's word-budget targets and Phase 3's before/after table are both measured
against these numbers, using the same `texcount -brief -1` method, so the
comparison is apples-to-apples regardless of how the original supervisor
estimate (65,000 / 16,100 / 29,700) was produced.

## Phase 0 actions taken

1. Working tree was not clean at the start of this task: `data/cycle_history.db`
   and `models/experiments.json` carried uncommitted changes from earlier,
   unrelated local app usage (a stray Model Forge training run dated
   2026-09-02, never used to produce any reported thesis figure). Neither file
   is thesis content. Stashed rather than discarded or committed, so they are
   recoverable (`git stash list`) but do not pollute this task's baseline or
   get mistaken for an official result.
2. Tagged the pre-task commit `5a6380a` as `long-version-234p`.
3. Created branch `concise-version` from `main`.
4. Copied `thesis_latex/{appendices,chapters,figures,frontmatter,bib,
   preamble.tex,references.tex,main.tex,README.md}` to `thesis_concise/` as
   plain file copies (verified: no symlinks, `diff -rq` identical at copy
   time). Build artifacts (`main.aux/.log/.out/.toc/.lof/.lot/.fls/
   .fdb_latexmk`) were **not** copied — they regenerate on first compile and
   copying stale ones from the long version's build would serve no purpose.
5. Compiled `thesis_concise/main.tex` standalone and confirmed it reproduces
   the long version's build exactly (234 pages, 0/0/0 errors/undefined/
   multiply-defined), establishing that the copy is faithful before any
   content edit is made.

## Phase 1 — Audit and plan (complete)

All six chapters and all seven appendices were read in full before planning.
`REVISION_PLAN.md` contains the redundancy map, the complete section-by-
section traceability matrix (every section/subsection of Ch.1–6 and App.A–G),
the proposed structure with word budgets, and the figures/tables plan.
`OPEN_QUESTIONS.md` lists three items needing your decision before or during
Phase 2. Both committed; Phase 2 (chapter-text editing) has not started and
will not start until you approve the plan.

## Phase 1 revision (2026-12-05, per your review)

The first `REVISION_PLAN.md` had a budget that didn't add up (its own
per-section actions implied ~12,000 words for Ch.3, not the stated
8,000–9,000 target) and missed the Ch.3↔Ch.4/5 redundancy the supervisors
flagged as the main point. Revised:
- Added redundancy-map items 16–22 (Ch.3↔Ch.4/5 pairs: the non-significant-
  result interpretation, the MLP verifier's leakage argument, problem
  formulation, counterfactual-metrics/desiderata mapping, why-CV-mean, plus
  two items reclassified as "condense for density, not dedup").
- Replaced both chapter sections with per-subsection current→planned word
  tables (measured with `texcount -sub=subsection`, not estimated), checked
  to actually sum to the targets: Ch.3 → ~8,890 words, Ch.4 → ~17,190 words.
- Appendix C (old numbering) now stays **fully unchanged including §C.8**,
  per your instruction — the merged §4.10 points to it rather than trimming
  it, reversing this plan's earlier proposal to trim §C.8 slightly.
- Ch.2 no longer has a forced ≤10,000 ceiling — only the dataset-bullet trim
  (map item 13) applies, per your instruction.
- All three Open Questions resolved and locked (see `REVISION_PLAN.md` §6 /
  `OPEN_QUESTIONS.md`): drop Appendix B's three source-paper-only facts;
  condense the ProBayes probe to ~500–600 words; fix the two pre-existing
  `thesis_latex/` defects directly.
- The two pre-existing defects (Appendix E's 10-instance `\cite{refN}` bug —
  recounted from an original undercount of 8; and ch3 §3.2.2's wrong
  Appendix-B/Chapter-4 pointers) were fixed in `thesis_latex/` as a separate
  commit on `main` (`1ceb8a5`), tag `long-version-234p` left unmoved,
  recompiled clean at 234 pages.

## Phase 1 second revision (2026-12-05, per your review)

The Ch.4 "Now" column summed to 23,078, not 26,964 — a 3,886-word gap, not
rounding. Root cause, found by rebuilding the table from every raw
`texcount -sub=subsection` row in `ch4.tex` and `ch5.tex` rather than
re-estimating: (1) `ch5.tex`'s own 171-word chapter-opening transition
paragraph was never assigned a row — cut, since the merge makes the
chapter-to-chapter bridge it was written for obsolete; (2) §5.2.3 (918
words) was described as split between §4.5 and §4.8 in prose but never
actually added into either row's sum — read the subsection to find the real
~365/~553 word boundary rather than guessing, now two explicit rows; (3)
content moved out of Ch.3 (§3.6.1 → §4.6, §3.6.6 and §3.9.4 → §4.5) was
named in Ch.3's "Action" column but never added into the receiving
section's total — now explicit rows there too. Corrected Ch.4 table: Now =
27,472 (higher than the 26,964 baseline because the ~510 words moved in
from Ch.3 are shown in both chapters' tables, not double-counted in the
thesis as a whole), Planned = 17,190, both sums verified by hand. Ch.3's
stated planned total was also a transcription error against its own row
sums (8,810 stated vs 8,891 actual) — corrected to ~8,890.

## Phase 2 — Chapter 3 (2026-12-05)

Added `check_crossrefs.sh`: scans `chapters/*.tex` and `appendices/*.tex`
(front matter excepted) for typed `§digit`, `Chapter digit` and
`Appendix letter` references that bypass `\ref`/`\cref`. Baseline across the
whole body: 593 hard-coded references, 161 of them in `ch3.tex` alone.

Rewrote `chapters/ch3.tex` to the budget in `REVISION_PLAN.md`: every
section/subsection condensed per its planned word count, §3.6.1's
threshold-implication discussion and §3.6.6's leakage/circularity argument
trimmed with the removed content's substance now expected in the merged
Chapter 4 (not yet written — Ch.3 is edited standalone first per your
checkpoint structure), §3.9.4's non-significant-result interpretation cut to
one sentence, §3.9.2 and §3.4.4 reduced to procedure-plus-pointer, §3.2.6/
§3.2.7 condensed into two short subsections (labels kept intact since
`ch4.tex` cites `§3.2.7` directly), §3.3 reformatted as a compact table,
§3.7's seven modules collapsed into one summary table with each module's
original label preserved as a table-cell anchor (confirmed necessary: §3.7.3
alone is cross-referenced by name three times from `ch4.tex`). Appendix B's
removal is not yet executed (that is appendix-phase work) — §3.4.3 already
carries the sole authoritative hyperparameter table.

Every one of Ch.3's 161 hard-coded references converted to `§\ref{label}` /
`Chapter~\ref{label}` / `Appendix~\ref{label}`, using the document's existing
"§\ref{}" convention (not cleveref's auto-generated wording, to stay visually
consistent with other already-correct examples in the long version). Five
deviation-item markers ("Deviation §1"..."§5") were renamed to plain numbers
once I confirmed they were a local enumeration reusing the § symbol, not
actual section cross-references — a false positive the check script
correctly flagged for inspection rather than silently accepting.

**Results:** `ch3.tex` word count 9,068 combined (text 8,382 + headers 168 +
captions 518) — inside the 8,000–9,000 target. `check_crossrefs.sh ch3.tex`:
0 remaining. Whole-document compile: 0 errors, 0 undefined/multiply-defined
references (one multiply-defined label was caught and fixed — a new table
was missing `\endfirsthead`, so its caption reprocessed on a page break,
alongside the same latent bug in three other new tables, now fixed in all
four). Overfull-hbox check isolated to ch3.tex's own compile range: 19 boxes,
largest 141.6pt — compared against the untouched long version's unedited
`ch3.tex` compiling at 22 boxes with a larger worst case (147.0pt), so this
is a pre-existing characteristic of the chapter's long `\texttt{}` file-path
strings, not a regression. **Page count: 223** (was 234 at the Phase-0
baseline; the full page-count change will be reported again after every
chapter is edited, since later chapters still carry their own cuts).

Cross-reference check across the whole body after this commit: 432 hard-coded
references remain (was 593), all in chapters/appendices not yet edited —
expected, and tracked at every future checkpoint.

## Phase 2 — citation and reference-check fixes (2026-12-05)

The Ch.3 condensing pass had dropped citation [85] (E. S. Page, 1954, the
Page-Hinkley test's own source) from the drift-monitoring summary-table row
in `ch3.tex` §3.7, leaving it uncited in the body. Restored. Added
`check_uncited_refs.sh`, parallel to `check_crossrefs.sh`: scans every
`\bibitem{refN}` in `references.tex` against the body and fails if any has
zero citations remaining (99 references total; 0 uncited after the fix).
Rule going forward, per instruction: no entry is ever removed from
`references.tex`.

## Phase 2 — Chapter 4 merge (2026-12-05)

Merged old `ch4.tex` (Results and Evaluation) and `ch5.tex` (Discussion)
into one new `chapters/ch4.tex`, "Results and Discussion", per the budget in
`REVISION_PLAN.md`. Old `ch5.tex` deleted; old `ch6.tex` renamed to
`ch5.tex` (LaTeX's automatic chapter numbering absorbs the shift — no label
changes needed for chapters not yet converted). `main.tex`'s include list
updated to match.

Content moved out of Ch.3 for Ch.4 to carry, retrieved verbatim from
`thesis_latex/chapters/ch3.tex` at tag `long-version-234p` and integrated:

| Moved from Ch.3 | New location in Ch.4 |
|---|---|
| §3.6.1's "why a margin above 0.5" implication discussion (the threshold is a designed, swept parameter) | §4.6 "Tier Cascade Sensitivity", opening paragraph, directly motivating the threshold sweep |
| §3.6.6's verifier leakage argument and "what the verifier does and does not establish" | §4.5.1 "Validator Confirmation Rates", the independence/leakage paragraph immediately following the circularity mechanism |
| §3.9.4's "Interpretation of a non-significant result" | §4.5.4 "Statistical Significance", the paragraph beginning "This was prepared for in advance" |

Every pre-existing label from old `ch4.tex`/`ch5.tex` that other chapters
(chiefly the already-converted `ch3.tex`) reference by name was preserved
at its new location rather than dropped — found by grepping `ch3.tex` for
every `\ref{}` target and cross-checking against both old files' label
lists before deleting `ch5.tex`. Four were missed on the first compile
(`what-the-shap-attributions-say-about-the-process`,
`why-the-ablation-comparison-generalises-the-finding`,
`implications-for-xai-practice-in-manufacturing`, and one label
(`why-self-validated-counterfactuals-overstate-resolution`) the merged
prose itself came to depend on) and surfaced immediately as "undefined
reference" warnings on the first full compile — each was added back as an
inline anchor at the paragraph now carrying that content, and a second
compile confirmed zero undefined references. The `threats-to-validity`
section-level label (merged into the combined Limitations section) needed
the same fix, added as an unnumbered `\subsection*` anchor.

**Results:** `ch4.tex` word count 19,229 combined (text 17,786 + headers 222
+ captions 1,221) — above the ~17,190 projected in the revised budget table.
The overage is concentrated in sections carrying protected content
(Independent Validation and the Circularity Finding alone is ~4,000 words,
against a 3,650 projection) plus three sections (Classification Performance,
Explanation Results, Tier Cascade Sensitivity) where the per-subsection
projection was simply too tight given the tabular/numeric content each
genuinely requires — a projection miss on these three, not scope creep in
the protected sections. One real cut was made to bring the total down
partway: the closing Summary section, which had drifted to 912 words against
a 400-word target by re-arguing points the chapter had already made in full,
was tightened to a single paragraph restating only the RQ table and the
one-paragraph result, at no loss of content since every point it used to
re-argue is stated in full earlier in the same chapter. `check_crossrefs.sh
ch4.tex`: 0 remaining (every hard-coded reference drawn from either old
file, or introduced by the merge itself, converted). Whole-document
compile: 0 errors, 0 undefined/multiply-defined references. **Page count:
208** (was 223 after Ch.3 alone, 234 at the Phase-0 baseline).

Cross-reference check across the whole body: 162 hard-coded references
remain (was 432 before this checkpoint, 593 at Ch.3's checkpoint), all in
`ch1.tex`, `ch2.tex`, `ch5.tex` (old `ch6.tex`), and the appendices — not yet
edited, tracked at every future checkpoint. Uncited-reference check: 0 of 99.

## Phase 2 — Ch.4 correction, template spacing, second condensing pass (2026-12-05)

Restored two SHAP values (plasticizing time 0.0700, filling time 0.0522)
dropped from the global-SHAP paragraph in `ch4.tex` during the merge.

Added PPU template line spacing to `preamble.tex`: `setspace` with
`\onehalfspacing` globally, `etoolbox` `\AtBeginEnvironment` hooks reverting
`longtable`/`tabular`/`thebibliography` to `\singlespacing`, and
`\captionsetup{font={small,singlespacing},...}` for captions. **Page count
at this spacing, current state: 235** (you measured 245 on your end;
discrepancy noted, not resolved — possibly a different commit or pass
count). Page counts are reported at this spacing from here on.

The integrity rule for condensing changes: no longer "certain sections
stay near full length" but "every number, claim, and limitation stays at
the same strength; prose may be shortened anywhere," including in the
previously-protected sections of Ch.3 and Ch.4.

New body targets for a second condensing pass: Ch.1 ~2,500 (was 3,470),
Ch.2 ~6,500 (was 10,733), Ch.3 ~7,500 (was 9,088, already condensed once),
Ch.4 ~12,000 (was 19,231, already condensed once), Ch.5 ~2,500 (was 4,318)
— body total ~31,000 (was 46,840), targeting ~185–190 pages at 1.5 spacing.
Ch.2 specifically: §2.7 (validation of explanations) and §2.8 (gap and
positioning) condensed least; §2.1–§2.6 condensed hardest. Full per-section
budget tables (every row sum checked by hand before writing, learning from
the Ch.4-merge reconciliation correction earlier in this project) are in
`REVISION_PLAN.md` §8.

No chapter content has been edited under this pass yet. Waiting for
approval before starting with Ch.1.

## Still to come

- Phase 2b (pending approval): second condensing pass, Ch.1 first, then
  Ch.2, Ch.3, Ch.4, Ch.5, same one-chapter-at-a-time checkpoint pattern.
- Phase 2: the appendix restructure (merge D+E, drop B, re-letter, fix the
  identical `\cite{refN}` bug already fixed in `thesis_latex/` for this
  tree's copy of `appendices/appE.tex`) — after the second condensing pass.
- Merge `main` into `concise-version` before Phase 3, per instruction, so the
  Phase-3 diff against `thesis_latex/` is against `main` (which carries fix
  `1ceb8a5`) rather than showing that commit as a spurious difference.
- Overfull-hbox cleanup (deferred to Phase 3 per instruction, using `xurl`
  and `\path{}` for long file paths — not exempted by being pre-existing).
- Citation-reordering script (Phase 3, per instruction): renumber typed
  citations and reorder `references.tex` by first appearance in the final
  text, verifying every `\bibitem` is cited in order. Not written yet —
  explicitly scoped to Phase 3.
- This file's "What was removed," "Dropped references," "Re-lettered appendix
  map," and "Remaining placeholders" sections are filled in during Phase 3,
  after editing is complete.

## Phase 2 — dropped-number check and remediation (2026-12-05)

Added `check_dropped_numbers.sh`: extracts every decimal, percentage, and
count from `thesis_latex/`'s chapters and from `thesis_concise/`'s chapters
and appendices (after stripping section/table/chapter/appendix numbers,
`\label`/`\ref`/`\cite`/`\hypertarget`/`\includegraphics` arguments, and
LaTeX table column-width markup), and reports the set difference as a
candidate list for manual triage — a result value may never be marked
intentionally removed. Run before starting the second condensing pass, as
a correctness check on the first pass (Ch.3, Ch.4):

**27 candidates found, triaged one by one:**

| Value | Disposition |
|---|---|
| 0.0092 (RF/XGB/GB CV-mean range) | **Restored** — §4.2 Algorithm Comparison |
| 0.34 (plasticizing time's raw σ, vs. 0.43 for cycle time) | **Restored** — §4.3 Most Frequently Adjusted Parameters |
| 3.70, 75.0 (card U2's reconciled aggregate ratings) | **Restored** — a full construct-validity paragraph on card U2 had been cut from §4.8; added back |
| 1.4, 113, 154, 14.7, 22.1, 350, 400\*, 410, 420, 450, 460, 600, 650, 800, 29, 74.78, 75.79 (ENGEL machine specification and the machine-envelope utilisation table) | **Restored** — the full specification table and the full utilisation table had been cut from Ch.3 §3.2.6, replaced with a sentence that incorrectly claimed they were "reproduced in Appendix A" (they were not — a factual error, also fixed). Both tables are back in §3.2.6 in full. |
| 0.019, 0.020 (rounded CV-std aside) | Intentionally removed — exact values 0.0190/0.0202 remain in Table 3.6 |
| 0.22 (rounded plasticizing-time delta) | Intentionally removed — exact value +0.2232 remains in Table 4.16 |
| 0.516, 0.678 (rounded proximity comparison) | Intentionally removed — exact values 0.5161/0.6783 remain in Table 4.18/4.20 and in the actionability paragraph |
| 8.288 (rounded PSI saturation value) | Intentionally removed — exact value 8.2883 remains in Table 4.24 and in prose |

\* "400" was an extraction artefact (comma-separated "2,400" split by the
check's own regex), not an independent missing value — covered by the
ENGEL table's restoration regardless.

After remediation: 6 candidates remain, all in the "intentionally removed,
exact value present elsewhere" category above — re-running the script
after each fix confirmed no new drops were introduced. Rebuilt clean: 0
errors, 0 undefined/multiply-defined references, 236 pages. `ch3.tex` now
9,116 words combined (was 9,088 before this remediation), `ch4.tex` now
19,358 (was 19,229) — both baselines shift slightly going into the second
pass; the per-section budget in `REVISION_PLAN.md` §8 was written against
the pre-remediation baseline and is not re-derived, since the actual
post-pass numbers will be measured fresh at each checkpoint regardless.

## Phase 2b — Chapter 2, first checkpoint of the second pass (2026-12-05)

Rewrote `chapters/ch2.tex` to the budget in `REVISION_PLAN.md` §8.5: §2.7
(Validation of Explanations) and §2.8 (Research Gap and Positioning) cut
least (16%, 15%); §2.1 and §2.2–§2.6 cut hardest (41–49%), with §2.4
(Explainable AI) given more room than the rest of that range since Ch.3/
Ch.4 depend on its SHAP/LIME/counterfactual-desiderata definitions. Every
one of the 76 distinct citations in the chapter was tracked individually
while condensing to confirm none went uncited — `check_uncited_refs.sh`
confirms 0 of 99. All 13 of the chapter's hard-coded cross-references
converted to `\ref`, including one inside a figure caption.

Running `check_dropped_numbers.sh` against the result found two gaps in
the script itself (not in the chapter): it stripped the `§` symbol but not
the spelled-out word "Section" before a number, and didn't handle
"Sections 2.4.5--2.4.6"-style plural ranges — both fixed, now stripping
`Section(s) N(.N)*(--N(.N)*)?` alongside `§N`. After the fix, one new
genuine candidate: "0.3" from an illustrative hypothetical example
("reduce mold temperature by 0.3°C") in the counterfactual-formulation
discussion — not a result value, and marked intentionally removed on that
basis (the sentence was cut for length; nothing it illustrated was a
measured result). The six candidates already triaged at the previous
checkpoint (rounded restatements with exact values surviving elsewhere)
remain the same and need no new action.

**Results:** `ch2.tex` 6,676 words combined (text 6,197 + headers 199 +
captions 280) — target was 6,500, 176 over (2.7%). Whole-document compile:
0 errors, 0 undefined/multiply-defined references, **227 pages** (was 236).
Whole-body cross-reference count: 149 (was 162). Uncited: 0 of 99.
Dropped-number candidates: 7, all triaged, none requiring restoration.

One fix carried forward into the next commit per the user's instruction:
in Ch.2's Statement of Contribution, the novelty claim's hedge and
evidence link were restored — "To the best of the author's knowledge, and
on the basis of the searches described in §\ref{search-protocol}, no
existing study integrates..." (previously shortened to a bare "To the
author's knowledge, no existing study integrates..."). New standing rule
for the remaining chapters: claims of absence or novelty keep their full
hedge and their evidence link; this was checked against `ch4.tex` below
and found already intact.

## Phase 2c — Chapter 4, second checkpoint of the second pass (2026-12-05)

Condensed `chapters/ch4.tex` section by section against the per-section
budget in `REVISION_PLAN.md` §8.7 (~12,000 words), under the relaxed rule
that prose may be shortened anywhere as long as every number, claim,
p-value, and limitation survives at full strength. Every section and
subsection was edited: Experimental Setup; Classifier Performance
(Algorithm Comparison, Champion Performance, Per-Class P/R, Confusion
Matrix, Threshold Behaviour/ROC, Comparison with Reference); Explanation
Layer Results (Global SHAP, the melt/mold channel finding, Local
Explanations/SHAP-LIME Agreement, Computational Cost); Counterfactual RCA
Results (Resolution Rates, Tier Activation, Most-Adjusted Parameters,
Worked Example); Independent Validation and the Circularity Finding (left
essentially untouched — already at budget and this is the thesis's
central section); Tier Cascade Sensitivity; Drift Detection Validation;
Expert Evaluation Sub-Study; Practical Implications; Limitations and
Threats to Validity (left essentially untouched — already under budget);
Summary.

**The ~12,000-word target was not reached.** Final combined count is
13,359 words (text 11,916 + headers 222 + captions 1,221), 1,359 over
target (11.3%). This is reported rather than hidden: Independent
Validation and the Circularity Finding (2,768), Limitations and Threats to
Validity (1,737), and Practical Implications (842) were left alone because
they were already at or under their own sub-budgets; every other section —
Experimental Setup, Classifier Performance, Explanation Layer Results,
Counterfactual RCA Results, Tier Cascade Sensitivity, Drift Detection
Validation, Expert Evaluation Sub-Study, and Summary — was cut, but the
chapter's density (every subsection carries multiple hard numbers that
cannot be removed) meant each further cut yielded diminishing returns in
words per edit while the risk of damaging a number, a hedge, or a
cross-reference rose. Further cutting was stopped at this point rather
than pushed to the exact target at that risk; the gap is available for a
further pass if the user wants one.

Checked specifically against the new hedge/evidence-link rule: every
absence/novelty claim in `ch4.tex` ("no claim of parity or superiority is
made," "no result here depends on its physical identity," "no result from
it is claimed," "the magnitude's transfer is not claimed," etc.) retained
its qualifying language and its supporting cross-reference through this
round of trimming.

Dropped-number check against the full old-vs-new corpus found 7
candidates, all triaged as non-drops: 0.019/0.020, 0.22, 0.516/0.678, and
8.288 are all rounded restatements with the exact value present at higher
precision elsewhere in `ch4.tex` (0.0190/0.0202 in Table 4.3; 0.2232 in
Table 4.16; 0.5161/0.6783 in Table 4.18/4.20; 8.2883 in Table 4.24 and
prose); 0.3 is the same illustrative-hypothetical example from `ch2.tex`
already triaged at the previous checkpoint. None require restoration.

**Results:** `ch4.tex` 13,359 words combined (text 11,916 + headers 222 +
captions 1,221) — target was 12,000, 1,359 over (11.3%). Whole-document
compile: 0 errors, 0 undefined/multiply-defined references, **216 pages**
(was 227). Whole-body cross-reference count: 0 hard-coded in `ch2.tex`/
`ch4.tex`. Uncited: 0 of 99. Dropped-number candidates: 7, all triaged,
none requiring restoration.

Commit bundles this chapter's edits together with the Ch.2 Statement-of-
Contribution hedge fix above, per the user's instruction to carry that fix
into the Ch.4 commit rather than commit it separately.

Next checkpoint: Chapters 1, 3, and 5 together (final checkpoint of this
pass).

## Phase 2d — Chapters 1, 3, 5; appendix restructure; Phase 3 (2026-12-05)

Condensed `chapters/ch1.tex` and `chapters/ch5.tex` against their
`REVISION_PLAN.md` §8.4/§8.8 budgets, and `chapters/ch3.tex` against §8.6
(a lighter, 13–29% second-pass trim on an already-condensed chapter).
Discovered along the way: ch1.tex and ch5.tex still carried hardcoded
cross-references to the *pre-merge* Ch.4/Ch.5/Ch.6 numbering ("§5.1.3",
"§6.4", "Chapters 1, 3, 4, 5 and 6", etc.) — these were apparently never
converted when the Ch.4+5 merge happened earlier in this project. All were
mapped to current `\ref` labels by theme/content (not by old position,
since the merge changed which old section landed where) and fixed; ch5.tex's
closing note ("the consolidated reference list [1]–[91] follows this
chapter") was also corrected to [1]–[99] and reworded to self-reference
("this chapter" rather than a hardcoded "Chapter 6", since this chapter
is now the last one).

**Results:** ch1.tex 2,892 combined (target 2,500, 392 over, 15.7%); ch3.tex
8,992 combined (target 7,500, 1,492 over, 19.9%); ch5.tex 3,468 combined
(target 2,500, 968 over, 38.7% — the largest proportional overage of this
pass). All three stopped short of target for the same reason as the Ch.4
checkpoint: further cuts began trading off against a number, a hedge, a
cross-reference, or a citation. Full per-section tables in
`REVISION_PLAN.md` §8.4b/§8.6b/§8.8b.

**Appendix restructure**, per the table in `REVISION_PLAN.md` §3 ("Proposed
new structure"): Appendix B (Hyperparameter Provenance and Deviation
Analysis) deleted — confirmed orphaned first (`grep` for its own label,
`hyperparameter-provenance-appendix`, found it nowhere else in the
document; its content was already fully absorbed into ch3.tex §3.4.3 during
an earlier phase). Appendices D (Artefact Index) and E (Selected Code
Listings) merged into one appendix, keeping D's own chapter label
(`artefact-index`) since ch4.tex already pointed `\ref{artefact-index}` at
it; D's and E's own `\section`s demoted to `\subsection`s under two new
top-level sections, "Artefact Index" (§C.1) and "Selected Code Listings"
(§C.2). Found and fixed the 10-line `\cite{refN}` bug while merging E's
code listings in: Python array-indexing syntax (`proba[0]`, `proba[1]`,
`proba[2]`, etc.) inside `\begin{verbatim}` blocks had been corrupted at
some earlier point to `\cite{ref0}`, `\cite{ref1}`, `\cite{ref2}` — since
`\cite` is not interpreted inside `verbatim`, this would have rendered as
the literal text `\cite{ref0}` in the printed code listing. All 10 lines
(13 individual occurrences) restored to `[0]`/`[1]`/`[2]`. `main.tex`'s
appendix `\input` list updated to drop B and E; re-lettering (A unchanged,
old C → B, merged D+E → C, old F → D, old G → E) is automatic from `\input`
order, so no `\label` string needed renaming anywhere — except 8
manually-typed "Figure F.N" captions in old Appendix F (now D), which are
plain text, not `\ref`-driven, and were hand-relabelled "Figure D.N".
Appendix G gained one dated line (per the plan) noting this concise
version's own preparation, under the same AI-tool-use disclosure standard
as the rest of that appendix.

All seven original appendix files turned out to carry hardcoded
cross-references to the pre-merge chapter numbering (95 instances total,
only `appA.tex` was already clean) — these were not part of the original
per-checkpoint scope but surfaced during the restructure and were fixed
the same way as Ch.1/Ch.5's: by theme, not position. One debugging note:
a stray sed invocation briefly corrupted four `§\ref{...}` calls in
`appG.tex` into literal carriage-return bytes (visible as `§<CR>ef{...}`
in a hex dump) — PowerShell's `[System.IO.File]` byte-level replace fixed
it where `sed`'s backslash handling in this shell kept failing; this is
recorded here in case the same shell quirk appears again in a future
session.

**A real LaTeX bug, not a cross-reference typo:** the merged appendix's
opening paragraph originally forward-referenced its own §C.1/§C.2 by
`\ref{}` in the chapter's very first paragraph (before any `\section`).
That specific pattern — a forward `\ref` to a same-chapter label, in the
prose immediately after `\chapter{}` and before the first `\section` —
rendered as `??` in the final PDF and stayed undefined across more than
five consecutive xelatex passes and a fully clean aux/toc wipe, regardless
of what the label was named (tested three different label strings). The
identical "forward-ref to a later label in the same chapter" pattern
works correctly elsewhere in this document (e.g. ch4.tex's opening
paragraph references `independent-validation-and-the-circularity-finding`,
defined far later in the same file, with no issue) — so the bug is
specific to this pattern occurring inside an `\appendix`-lettered chapter's
*opening paragraph* specifically, not to forward-references in general.
Root cause not fully isolated given the time available; worked around by
removing the forward-reference from that paragraph (it was not load-bearing
--- the text reads fine describing the two parts without naming their
section numbers). Flagged here so a future session doesn't waste time
rediscovering this if the same pattern is tempting elsewhere in an appendix.

**Phase 3a — citation renumbering, executed.** The script specified in
§8.10 item 3 was written (PowerShell, not bash, for reliable backslash
handling after repeated bash/sed backslash-escaping failures this
session) and run: scans the body in reading order (ch1–ch5, then
Appendix A, C, D, F, G) for every `{[}N{]}`, records first-appearance
order excluding ch5.tex's one descriptive citation-range ("the
consolidated reference list [1]–[99]", which names the list's span, not
a citation of reference 1 and reference 99 specifically), reorders
`references.tex`'s `\bibitem` blocks to match (block *content* moved; the
`\bibitem{refN}` key strings were left as they were, since nothing in this
document cites via `\cite{}` — only the rendered position matters), and
rewrites every in-text `{[}N{]}` to its new number in a single mapped
pass per file. Verified by re-scanning the renumbered body: the
first-appearance sequence is now exactly 1, 2, 3, …, 99 with no gaps or
repeats. `check_uncited_refs.sh` still reads 0 of 99 afterward.

**Phase 3b — overfull-hbox cleanup, executed within the scope the plan
specified ("using xurl/`\path{}`").** Added `\usepackage{xurl}` to
`preamble.tex` (after `hyperref`, before `cleveref`). Converted the 62
instances of `\texttt{...}` across chapters and appendices whose content
contains at least one `/` (the reliable signal that it's a file path or
URL, not a code identifier) to `\path{...}`, unescaping the `\_` sequences
`\path` doesn't need since it is verbatim. One exception left as
`\texttt{}`: `-\/-split`, a CLI-flag notation, not a path. This fixed the
two worst overfull boxes in the document (302pt and 187pt, both long file
paths in the merged appendix's asset-index tables) and brought the total
overfull-hbox count from 452 to 405. The remainder are either inside
`\begin{verbatim}` code listings (expected and acceptable for reproduced
source code; `\path{}` doesn't apply inside `verbatim` anyway) or single
long code identifiers with no `/`, `_`, or other break point, mostly in
narrow table columns — both categories fall outside the specific
"xurl/`\path{}`" remedy the plan named and are recorded here as a known,
lower-priority, separate formatting issue rather than silently left
unmentioned.

**One new dropped-number candidate found and restored this checkpoint:**
`3.565` and `3.606` — the unrounded intermediate values of
`int(ln(13)+1)` and `int(√13)` in ch3.tex's "Equivalent 4 — features per
split" discussion, present in the long version's prose but dropped when
the condensed prose jumped straight to "= 3" for both formulae. Restored
as `int(ln(13)+1) = int(3.565) = 3` and `int(√13) = int(3.606) = 3`. The
other 7 candidates the script found are the same rounding variants
already triaged at the Ch.4 checkpoint (exact values present elsewhere at
higher precision) plus the one illustrative-hypothetical example from
Ch.2 — none require further action.

**Final build:** 3 consecutive clean xelatex passes from a fully wiped
aux/toc state, 0 errors, 0 undefined/multiply-defined references,
**209 pages** (projected ~185–190 at the start of this pass). `check_crossrefs.sh`
(whole body): 0. `check_uncited_refs.sh`: 0 of 99. `check_dropped_numbers.sh`:
7 candidates, all triaged, none requiring restoration.

Second-pass body total: 35,387 words combined against a ~31,000 target
(4,387 over, 14.2%) — see `REVISION_PLAN.md` §9 for the full chapter-by-
chapter breakdown. This was the final checkpoint of the second condensing
pass.

**`thesis_latex/` check:** `git status --short -- thesis_latex/` on this
branch is clean — nothing in this pass touched it. `git diff main
concise-version -- thesis_latex/` is *not* empty, but for a reason
unrelated to this pass: `main` received commit `1ceb8a5` (the
user-approved long-version defect fix) fixing the same two defect
families this checkpoint independently found and fixed in
`thesis_concise/` — the `\cite{refN}` array-indexing corruption and a
wrong "Appendix B"/"Chapter 4" cross-reference — and `concise-version`
branched before that commit, so it never received it. This is pre-existing
branch divergence, not something introduced here; merging `main` into
`concise-version` (already flagged as a deferred Phase-3 task before this
checkpoint started) would resolve it, but was not part of what was asked
this round and has not been done.

No further chapter edits are planned unless the user asks for a third pass
to close the remaining word-count gap.

## Phase 3c — undefined reference, PPU template, Ch.3 third pass, overfull boxes (2026-12-05)

**Correction to Phase 2d.** The Phase 2d report of "0 undefined references"
was wrong. That build reused stale `.aux` content still holding the label
`what-the-shap-attributions-say-about-the-process`; a build from a fully
wiped state printed "??" at ch3.tex:297, ch4.tex:752 and ch4.tex:1583. All
three now point at `global-shap-feature-importance`. The "??" in the merged
appendix's opening paragraph described in Phase 2d was most likely the same
stale-aux effect, not a LaTeX bug specific to appendices. From now on every
build uses `build_clean.sh`: delete all .aux/.toc/.lof/.lot/.out, three
XeLaTeX passes, then grep the log for "undefined" (and report errors,
multiply-defined labels, overfull boxes > 10 pt and the page count).

**PPU template (§6 of the brief), applied.**
- Front matter in template order: title page → approval page → English
  abstract → Arabic abstract → declaration → statement of permission to use
  → dedication → acknowledgement → list of abbreviations → list of figures →
  list of tables → table of contents. New files: `frontmatter/approval.tex`,
  `permission.tex`, `dedication.tex`. The title page counts as page i,
  unnumbered; front matter runs i–xxi.
- Title page in the four-area layout: (I) Palestine Polytechnic University /
  Deanship of Graduate Studies and Scientific Research / Master Program of
  Intelligent Systems, 12 pt; (II) title, 16 pt bold; (III) "By" and the
  name, 14 pt; (IV) supervisor, co-supervisor, the template's degree
  statement and `[Month, Year]`, 12 pt, at the bottom. No joint-program
  content.
- English abstract: thesis title and "by Obadah AlQawasema" above the heading
  "ABSTRACT"; one paragraph of **350 words** (was 378 words of body text in
  four paragraphs; the baseline's 391 is texcount including the keywords).
  Every number in the old abstract is still there (checked by extracting the
  number sets of both versions); the cuts are prose only. Nothing was
  strengthened (e.g. "confirms 6.43%" was not changed to "confirms only").
- Arabic abstract: rebuilt from `abstract_ar_source.tex` on A4 with the
  thesis margins, now carrying the Arabic title, the Arabic name
  (عبادة كمال القواسمه) and the heading ملخص, on one page at 1.25 line
  stretch (the 1.5 rule is stated for the English abstract only). The Arabic
  title is a new translation and is listed as a placeholder for review.
- Body layout: A4; margins 2.5 cm with a 3.5 cm left binding margin; Times
  New Roman 12 pt (TeX Gyre Termes fallback if not installed); 1.5 spacing,
  single-spaced tables, captions and references; tables set in 11 pt.
- Headings via `titlesec`: "CHAPTER n" / "APPENDIX X" on its own line, then
  the title, centred, 14 pt bold, new page; sections and subsections 12 pt
  bold; numbering depth limited to three levels (no `\subsubsection` exists
  in the body).
- ToC titled "Table of Contents", entries "CHAPTER n: Title" and
  "APPENDIX X: Title" (`tocloft`); LoF and LoT each with a
  "Figure | Description | Page" / "Table | Description | Page" header row.
- Page numbers bottom centre; running headers removed.
- Reference list headed "References" (was "Bibliography"). 84 entries had
  Markdown `*italics*` left from conversion, printing literal asterisks;
  converted to `\emph{}`. Two "FAT\*" venue names printed without their
  asterisk; fixed.
- Times New Roman lacks the "∈" glyph used once in ch4.tex; replaced with
  math-mode `$\in$`. The log now reports no missing characters.

**Stale references found and fixed in this phase.** In the front matter,
outside the checker's old scope: "Appendix G" (declaration), "§4.8" and
"Appendix C" (acknowledgement). Hard-coded table numbers left by pandoc, also
outside the checker's patterns: 21 "Table N.M" references across ch2, ch3,
ch4, appA, appD, appF and appG, plus one in a ch4 caption, now `\ref`.
These had drifted: e.g. ch3's "Table 3.1b" renders as Table 3.2, and
Appendix A's "Table 3.2" (the parameter table) renders as Table 3.3.
`check_crossrefs.sh` now scans `frontmatter/` too and flags hard-coded
"Table/Figure N.M". The eight screenshots in Appendix D (old F) had
hand-typed "Figure D.N." paragraphs instead of captions, so they were
missing from the List of Figures; they now use `\captionof{figure}` with the
page name as the LoF entry. Their text is unchanged.

**One wording fix in Ch.4.** Ch.4 was approved as-is, but its one-paragraph
summary read "confirms 10.00%, indistinguishable from chance by McNemar".
That says the 10.00% rate is indistinguishable from chance, which is not
what the test shows. The long version says "a difference McNemar's exact
test cannot distinguish from chance"; restored verbatim.

**Ch.3 third pass.** 8,992 → **7,484** words against the §8.6 target of
7,500, with every algorithm parameter kept. The per-section table is in
`REVISION_PLAN.md` §8.6c. The chapter's number, citation and `\ref` sets
were diffed against the committed version: nothing lost.

**Overfull boxes: 286 over 10 pt → 0.** (A clean build of the Phase 2d
state showed 286 over 10 pt and 402 in total; now 44 in total, the largest
5.8 pt.) Steps:
1. Appendix C's code listings use `fvextra`'s `Verbatim` with
   `breaklines`, `breakanywhere` and `\footnotesize` (set once with
   `\fvset`). The locally installed fancyvrb 5.0 (2026/12/01) is newer than
   the LaTeX kernel (2025-11-01) and fails on its new tagged-PDF hooks
   ("You can't use \relax after \the"), even in a minimal document. The
   preamble resets those hooks to fancyvrb's own no-op defaults, which is
   what fancyvrb does on a kernel without tagging support. This document
   does not produce a tagged PDF, so nothing is lost; the shim is
   documented in `preamble.tex` and can be deleted once the TeX
   installation is updated.
2. 223 identifier-like `\texttt{}` (file names, `key=value`, long class
   names) → `\path{}`, so `xurl` can break them (`texttt_to_path.py`).
   Captions, headings, figure environments and verbatim blocks were skipped.
3. `\emergencystretch=3em` for prose lines.
4. Column widths rebalanced by content in tables C.2–C.5, A.1, 4.4, 4.22,
   4.23 and the RQ summary table 4.29 (the ~100 pt one); column padding
   reduced to 3 pt in the three 8- and 9-column numeric tables (4.13, 4.22,
   4.23); "Non-conformance" headers and "RandomForestClassifier" given
   break points; three stacked headers in the ProBayes table; `\slash` in
   three slash-compounds; the questionnaire tables' 0.08 + 0.92 linewidth
   columns (12 pt over by construction) → 0.08 + 0.89.

**Check results (clean build).** 0 errors; 0 undefined references; 0
multiply-defined labels; 0 overfull boxes > 10 pt; **189 pages**.
`check_crossrefs.sh`: 0 (scope now includes front matter and Table/Figure
numbers). `check_uncited_refs.sh`: 0 of 99 uncited.
`check_dropped_numbers.sh`: 10 candidates. The 7 triaged earlier, plus 3
that are markup, not data: `4.21` and `4.23` (the typed "Tables 4.21 and
4.23" now a `\ref`) and `0.92` (the questionnaire column width, now 0.89).
`thesis_latex/`: untouched on this branch (`git status -- thesis_latex/`
clean).

## Phase 3d — code listings replaced with pseudocode (2026-12-05)

Supervisor direction: the appendix should present the method as pseudocode,
not code, and the methodology should point to it.

**What was converted.**
- Appendix C is retitled "Artefact Index and Algorithms". Its C.2 section is
  now "Algorithms". It replaces the 10 `Verbatim` code blocks of the old
  C.2.1–C.2.8 with:
  - a notation paragraph;
  - a configuration table (Table C.9: parameter | value | where used), which
    replaces the old C.2.1;
  - seven numbered algorithms, typeset with `algorithm` + `algpseudocode`,
    single-spaced, captioned "Algorithm C.n: …", with no list of algorithms;
  - a table of tests (Table C.10: claim | test | file), which replaces the old
    C.2.8.
- The seven algorithms:
  - C.1 three-tier cascade
  - C.2 acceptance criterion and verifier
  - C.3 Tier 1
  - C.4 Tier 2
  - C.5 physical bounds and recipe conversion
  - C.6 centroid-ablation baseline
  - C.7 comparison harness and McNemar test
- Each algorithm names its implementing file and function on a plain-text
  line beneath it.
- The explanatory paragraphs of the old listings were kept: the Tier-0
  validator-flag note, the three independence properties, the matched
  constants, and the leakage guarantee. One false sentence went out with
  them (see Q2 below).
- The shell block in C.1 "Reproduction Procedure" stays, as does the Appendix
  A `Verbatim` block. `fvextra` and its fancyvrb shim are therefore still
  needed. The unused `listings` package and its Python style were removed.

**Fidelity check.** Every line of each algorithm was read against `src/` and
`scripts/` at commit 282c7ba, not against the old listings.
- All constants match the code, the old listings and Ch. 3 §3.6:
  - 0.55, 0.02, 150, 5, 7, 15, 2,000
  - clip [−1, 1]
  - MLP (100, 50), 1,000 iterations, early stopping with 20 iterations
    without improvement
  - seeds 7 and 42
- Two code/text disagreements were found. Neither affects any reported
  number. Both are recorded in `OPEN_QUESTIONS.md` and await a decision; the
  pseudocode follows the code and Ch. 3 is unchanged on both points.
  - **Q1.** The whole-vector clip can move a Tier-1 "frozen" feature that was
    recorded outside the training range. The two affected evaluated cycles
    had that feature among their selected five, so the clipped change is part
    of the reported recipe.
  - **Q2.** `greedy_rca.py` defines its own copy of `TARGET_CLASSES`. The old
    listing text said it imports it.
- The appendix sentence "only the five indices are ever moved" became "only
  the five indices receive a direction and a step", which is what the code
  guarantees.

**Cross-references.**
- **Ch. 3, at the first description of each step:**
  - §3.6 intro → Appendix C.2
  - acceptance criterion → C.2
  - cascade figure → C.1
  - Tier 1 → C.3
  - Tier 2 → C.4
  - Tier 3 → C.1
  - physical bounds → C.5
  - MLP verifier → C.2
  - ablation → C.6
  - §3.9.4 statistical testing → C.7
  - §3.8.4 testing strategy → Table C.10
- **Ch. 4, one `\ref` each, no new text:**
  - §4.4 intro → C.1
  - §4.5.1 verifier → C.2
  - §4.5.3 ablation → C.6
  - §4.5.4 McNemar → C.7
- **Ch. 3 word count:** 7,484 → 7,484. The Tier-1 and Tier-2 "Search"
  sentences were shortened to make room, keeping every constant (0.02, 150,
  [−1, 1]).
- **Ch. 1 roadmap and SUPERVISOR_RESPONSE row 6:** updated to the new title.

**Pages.** The total is unchanged at 189. Appendix C is now pp. 136–151:
16 pages, against 18 with the code listings. The text before it grew by one
page.

**Checks (clean build).**
- 0 errors, 0 undefined references, 0 multiply-defined labels.
- 0 overfull boxes over 10 pt.
- `check_crossrefs.sh`: 0.
- `check_uncited_refs.sh`: 0 of 99.
- `check_dropped_numbers.sh`: the same 10 already-triaged candidates.

## Phase 3e — open-question decisions and leftover items (2026-12-12)

- **Q1 (decided: b).** One sentence was added to Ch. 3 §3.6.5. It says the
  clip to [−1, 1] acts on the whole scaled vector, so a non-selected parameter
  recorded outside the training range would also be moved onto its bound. In
  the evaluated data this arose twice (validation cycle 75, test cycle 253),
  both times on a selected parameter, changing no reported result.
  Ch. 3: 7,484 → 7,531 words.
- **Q2 (decided: a).** Ch. 3 is unchanged; Table C.9 states the copy.
- **English abstract: 350 → 341 words** by plain count (342 if the em dash
  is counted as a word). Every number is unchanged; this was checked by
  diffing the abstract's extracted numbers against the previous commit. The
  cuts:
  - "methodological" and "systems'" dropped;
  - "and an error structure confined entirely to" → "; errors were confined
    entirely to";
  - the dash-delimited aside about the verifier is now in parentheses;
  - "LIME local surrogates" → "LIME";
  - "is a property of the method class rather than of" → "belongs to the
    method class, not to".
- **Table of contents.** Removed the stray unnumbered "Threats to Validity"
  entry (`\addcontentsline` in ch4.tex). The heading stays in the text, inside
  the numbered §4.10 "Limitations and Threats to Validity". Making it a
  numbered subsection would have demoted its child subsections (internal,
  external, construct and conclusion validity) to its siblings.
- **Like-for-like page count re-measured.** The current sources were copied
  to a scratch folder and built with the long version's layout: 1-inch
  margins with a 0.5-inch binding offset, single spacing, TeX Gyre Termes;
  three passes, 0 errors. Result: **172 pages**, unchanged.
- **SUPERVISOR_RESPONSE page references refreshed** against the new build.
  Chapter 3 now starts on p. 34, so the later references move by one page.

## Phase 3f — validation report findings F1–F12 (2026-12-12)

Source: `claude/thesis_validation_report_908131a.md`. No number was changed;
the only values added are ones already in the thesis body (the abstract now
states 0.025, 0.153, 9 discordant pairs and ISO 9001).

- **F1 (expert discrimination).** "Real but partial" removed everywhere it
  appeared (English abstract, Ch. 1, Ch. 4, Ch. 5 contribution 8, Arabic
  abstract). Each now says ratings were significantly higher ($p = 0.025$
  after adjusting for participant and position) but willingness to act was
  not significantly higher (70.8% against 56.9%, $p = 0.153$).
- **F2.** §4.11 no longer says the second dataset "reproduces more
  sharply": it reproduces the direction only, at a smaller magnitude (50.0
  against 88.81). RQ4b row reworded the same way.
- **F3.** Ch. 1 objective 4: "direction and approximate magnitude" →
  "direction only".
- **F4.** Abstract: "consistent with" the discrepancy belonging to the
  method class, with "on 9 discordant pairs" added to the McNemar result.
- **F5.** Every figure, table and algorithm is now referenced in the text:
  52 insertions covering the 75 floats that had no `ef`, each placed at
  the sentence the float supports (script check: 110 floats, 0
  unreferenced). Appendix C's tables are named in its opening paragraph,
  Appendix D's eight screenshots and its role table in its opening
  sentence, Appendix E's tool table in its first sentence.
- **F6.** Ch. 1 listed six contributions and Ch. 5 eight. Ch. 1 now states
  the same eight, at the same strength as Ch. 5 (the mechanism as a
  hypothesis; the graded protocol; reproducibility). The Ch. 5 mapping
  table (old Table 5.1) was deleted as no longer needed.
- **F7.** Abstract: one sentence on ISO 9001 integration and on no recipe
  having been executed on a machine (physical validation is the principal
  open step).
- **F8.** Tier-0 counts made explicit (seven test, three validation).
- **F9.** One clause in §4.2.3 reconciles the eight escapes with the seven
  Tier-0 cycles.
- **F10.** E6–E8 named where the explanation-satisfaction subscale is
  reported.
- **F11.** RQ column of the summary table relabelled "Question (short
  form)".
- **F12 (Arabic abstract).** "ع = 0.180" → "قيمة p = 0.180"; "نموذج أساس
  مبتور" → "خط أساس بإزالة مكوّنَي SHAP وLIME". F1, F4 and F7 mirrored.
  To keep the page to one A4 sheet, line stretch 1.25 → 1.1 and paragraph
  skip 0.4em → 0.2em. The Arabic title is unchanged: the report finds it
  acceptable, with "ماكينات القولبة بالحقن" as the more technical option;
  left for an Arabic reviewer to confirm.
- Not applied: F13 (not requested).

**Check results (clean build).** 0 errors; 0 undefined; 0 multiply-defined;
0 overfull > 10 pt; **188 pages**. `check_crossrefs.sh`: 0.
`check_uncited_refs.sh`: 0 of 99. `check_dropped_numbers.sh`: 12
candidates, the 10 triaged earlier plus `0.32` and `0.38`, which are the
column widths (`p{0.32	extwidth}`, `p{0.38	extwidth}`) of the deleted
mapping table, not data. Like-for-like layout re-measured: **173 pages**
(was 172; the added contributions and references outweigh the deleted
table).

## Final state against the baseline

| | Long version | Concise version | Change |
|---|---:|---:|---:|
| PDF pages (each in its own layout) | 234 | 188 | −46 |
| PDF pages at the long version's layout (single spacing, its margins and font; re-measured 2026-12-12) | 234 | 173 | −61 (−26%) |
| Body pages (Ch. 1 to the last body chapter) | 154 | 114 | −40 |
| Ch. 1 Introduction | 3,470 | 3,001 | −14% |
| Ch. 2 Literature Review | 10,733 | 6,697 | −38% |
| Ch. 3 Methodology | 15,326 | 7,533 | −51% |
| Ch. 4 Results and Discussion (old Ch. 4 + Ch. 5) | 26,964 | 13,481 | −50% |
| Ch. 5 Conclusion and Future Work (old Ch. 6) | 4,318 | 3,437 | −20% |
| **Body total** | **60,811** | **34,149** | **−44%** |
| English abstract body (plain word count) | 378, in 4 paragraphs | 344, in 1 paragraph | |
| References | 99 | 99 | none dropped |

Words are `texcount -brief -1` text+headers+captions. The 1.5 spacing and
PPU margins required by the template add pages, which is why the
like-for-like row is given.

## What was removed, and why

Nothing that carries a result, a number, a claim or a limitation. Removed:
- **Appendix B** (Hyperparameter Provenance and Deviation Analysis), per
  supervisor note 5. Its content was already in §3.4.3 (the hyperparameter
  table, the five deviations, the measured tree depth). Three facts about
  the *source paper's* configuration only (gain-ratio minimal gain 0.01, no
  pruning, confidence voting) were dropped with your approval
  (`OPEN_QUESTIONS.md` item 1); none describes this thesis's model.
- **Repeated passages** listed in the `REVISION_PLAN.md` §2 redundancy map:
  evaluation design repeated as "experimental setup"; hyperparameter
  provenance narrated twice; computational-cost text in both Ch.3 and Ch.4;
  two threats-to-validity sections; three successive summaries ("Summary of
  findings", the Ch.5 summary, the Ch.6 conclusions); the circularity
  explanation given in Ch.3, Ch.4 and Ch.5; Ch.3 rationale that repeated the
  literature review. Each now appears once, with pointers elsewhere.
- **Results and interpretation in Ch.3**, which now appear only in Ch.4.
- **Connective prose and signposting** throughout ("As discussed in…",
  "stated in advance", restated framing), per the brief's editing rules.
- **The ProBayes probe narrative** shortened to ~500–600 words, every
  number kept (`OPEN_QUESTIONS.md` item 2).
The section-by-section destination of every old section is the traceability
matrix in `REVISION_PLAN.md` §3.

## Dropped references

None. All 99 references of the long version remain, each cited at least
once, numbered in order of first citation.

## Re-lettered appendix map

| Long version | Concise version |
|---|---|
| A — Specification of the Thirteen Process Parameters | A (unchanged) |
| B — Hyperparameter Provenance and Deviation Analysis | removed (content in §3.4.3) |
| C — Expert Evaluation Questionnaire Instrument | B |
| D — Artefact Index | C.1 (in C — Artefact Index and Algorithms) |
| E — Selected Code Listings | C.2 Algorithms (pseudocode; code stays in the repository) |
| F — Application Screenshots | D |
| G — Declaration of AI Tool Use | E |

## Remaining placeholders (author to fill in; highlighted yellow in the PDF)

- Title page: `[Month, Year]`.
- Approval page: internal and external examiner names and universities;
  defence date; name of the Dean of Graduate Studies and Scientific Research.
- Dedication text.
- Arabic abstract: the Arabic title is a new translation; confirm wording.
  Its source is `frontmatter/abstract_ar_source.tex`; rebuild with XeLaTeX
  and copy the PDF to `frontmatter/abstract_ar.pdf`.
- Acknowledgement: optional personal additions.
- Carried over from the long version: Table 4.1 operating system and
  version; Appendix A provisional controllability classification note;
  Appendix B researcher contact e-mail; Appendix E policy-text check, tool
  date ranges, additional tools, further prompts, and the Arabic-abstract
  review record.
