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
