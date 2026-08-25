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
