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

## Still to come

- Phase 2 (after approval): execute the plan chapter by chapter, compiling
  and committing after each.
- This file's "What was removed," "Dropped references," "Re-lettered appendix
  map," and "Remaining placeholders" sections are filled in during Phase 3,
  after editing is complete.
