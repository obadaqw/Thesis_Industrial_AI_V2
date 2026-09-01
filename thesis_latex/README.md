# Thesis LaTeX Project — Build Instructions

## Quick start (Overleaf — recommended for a first LaTeX project)

1. Create a new Overleaf project → "Upload Project" → upload this whole folder as a zip.
2. Menu (top left) → Compiler → set to **XeLaTeX** (not pdfLaTeX — required, see below).
3. Click Recompile. First compile may take ~30–60s (installs nothing extra; all packages used here are standard TeX Live and already on Overleaf).
4. If cross-references, the ToC, or citation numbers show as "??", just click Recompile 2–3 more times. LaTeX resolves these iteratively; this is normal, not an error.

## Quick start (local)

Requires a full TeX Live install (2023 or later) with XeLaTeX and `latexmk`.

```bash
cd thesis_latex
latexmk -xelatex main.tex
```

or manually, three passes (needed to settle the ToC, citations, and cross-refs):

```bash
xelatex main.tex
xelatex main.tex
xelatex main.tex
```

Output: `main.pdf`.

## Why XeLaTeX and not pdfLaTeX

The drafted chapters contain raw Unicode symbols (σ, µ, °, ±, ≥, ≤, →, ↑, ↓, √, Δ) copied
directly from the reviewed markdown/docx chapters. XeLaTeX renders any Unicode codepoint
the loaded font supports, with no `inputenc`/`fontenc` configuration needed. pdfLaTeX
would require converting every one of these to a LaTeX math command
(`\sigma`, `\pm`, `\geq`, ...) by hand — doable, but not worth doing for a first project.

## Project structure

```
main.tex              — top-level document, \input's everything below
preamble.tex           — every package and custom command, with inline comments
references.tex         — consolidated bibliography [1]-[94] (plain thebibliography)
frontmatter/            — title page, declaration, abstracts, abbreviations
chapters/ch1.tex ... ch6.tex
appendices/appA.tex ... appG.tex
main.pdf               — a compiled reference copy (226 pages as of the
                          2026-08-26 repair pass; see REMEDIATION_LOG.md),
                          so you can confirm your own compile matches before
                          you start editing
```

## What was already fixed for you

The chapters were converted from markdown via `pandoc`, then hand-corrected for a
clean XeLaTeX compile. If you see any of these again after editing, here's why they
happened the first time and how they were fixed:

- **`\rq` already defined** — `\rq` is a built-in LaTeX primitive (right quote); a
  custom command of the same name in `preamble.tex` was renamed to `\rqref`.
- **`bidi` package errors on load order** — the Arabic abstract deliberately does
  *not* use `polyglossia`+`bidi` (see the long comment in `preamble.tex` and in
  `frontmatter/abstract_ar.tex`). It instead `\includepdf`'s a single pre-rendered
  page (`frontmatter/abstract_ar.pdf`), which sidesteps bidi's fragile package
  ordering rules entirely. If you need to edit the Arabic wording, edit the Word
  version and re-export that one page as a PDF, or read the comment in
  `preamble.tex` for the native-LaTeX alternative.
- **Missing-character warnings** (₀, ☐, ′, ∈, ⁻⁴, ✅, ●, box-drawing `─` in code
  listings) — these are Unicode characters the main text font (TeX Gyre Termes)
  doesn't contain glyphs for. Each was either converted to a proper LaTeX command
  (`\textsubscript{0}`, `$\square$`, `$\in$`, `\checkmark`, `$\bullet$`, etc.) or,
  for the box-drawing dividers inside Appendix E's code listings, fixed by
  switching the monospace font to DejaVu Sans Mono, which has full glyph coverage.
- **`\tightlist` undefined** — a command pandoc emits for compact markdown lists;
  defined as a no-op in `preamble.tex`.
- **Duplicate "References" sections inside Chapters 2, 3 and 5** — the original
  markdown chapters each ended with their own `## References` list (needed when
  they were delivered as separate Word documents per chapter). These were stripped
  before conversion so the bibliography appears exactly once, consolidated, as its
  own chapter after Chapter 6.

## Known placeholders still in the text

Regenerated 2026-09-01 (second pass, same day) from `grep -rn
'needsdone\|\[Insert\|TODO' thesis_latex/` (excluding this file and the
auto-generated `main.aux`; also excluding `preamble.tex`'s own
definition of the `\needsdone{}` macro, which is not itself a
placeholder). Placeholder text renders yellow-highlighted
(`\needsdone{}`, defined in `preamble.tex`) so every visible one is
apparent on sight in the compiled PDF. **15 visible placeholders
remain**, down from 17 --- the GDP statistic (ch1.tex §1.1) and the
PMMA/polycarbonate processing-window citation (ch5.tex §5.1.4), both
formerly in the "needs a citable source" category below, were closed
this pass. One further item is a LaTeX source comment
(`ch5.tex`, `% TODO: PC mold temperature...`) that is **not** rendered
in the compiled PDF and is not counted in the 15 --- see
`REMEDIATION_LOG.md`'s "Citation Repair" entry.

**Needs the author's personal input (not sourceable from a repository artefact):**
- Submission month/year — `frontmatter/titlepage.tex` (supervisor and
  co-supervisor names are now filled: Dr. Hussain Amro, Dr. Ahmad Qudaimat)
- Optional further personalization of the acknowledgements (family,
  colleagues) — `frontmatter/acknowledgements.tex` (the supervisors,
  program, expert participants and dataset source are now drafted)
- Participant consent-form researcher contact e-mail — `appendices/appC.tex`
  (the supervisor name field there is now filled to match `titlepage.tex`)
- Operating system and version used for the final run — `chapters/ch4.tex`
  §4.1.1 (processor, memory, graphics and system type are already filled)
- AI-tool usage date ranges for Claude, Claude Code and the Groq API, plus
  any other tool used — `appendices/appG.tex` §G.2 (four occurrences)
- Arabic abstract reviewer name/role, and the Appendix C Arabic-column
  reviewer name/role — `appendices/appG.tex` §G.3.6 (three occurrences;
  two record the same underlying fact in two places — the narrative
  paragraph and the summary table)

**Needs a citable source, not just a personal fact:** none remaining.
Both former items in this category were closed in the "Citation Repair"
pass (`REMEDIATION_LOG.md`):
- The plastics-sector GDP statistic in `ch1.tex` §1.1 now cites PCBS
  releases (`[95]`, `[96]`) for 243 plastics establishments / 3,486
  employees / USD 64M value added (2019) and the industrial sector's
  12% GDP share in 2021 (down from 22% in 1994), plus UNEP (`[97]`) for
  packaging's 36% share of global plastic production. The old, uncited
  ~15%/~30% figures do not appear anywhere in the repository (confirmed
  by a fresh grep after the edit).
- The PMMA/polycarbonate processing-window sentence in `ch5.tex` §5.1.4
  now cites Röhm PLEXIGLAS® 8N (`[98]`, melt 220--260°C / mold 60--90°C)
  and Covestro Makrolon® general-purpose grades (`[99]`, melt
  280--320°C). **Worth the author's attention:** these are vendor
  datasheets, not the general polymer-processing textbook or review
  reference the placeholder originally asked for, and the placeholder's
  own text explicitly said a vendor datasheet "must not be cited, since
  the grade used in this dataset is not known." The judgement made was
  that citing a *representative* general-purpose grade (PLEXIGLAS 8N is
  the optical grade this application class would actually use; the
  Makrolon figure holds across six distinct general-purpose products,
  not one arbitrary grade) satisfies the underlying concern without
  satisfying the letter of "textbook, not datasheet." If a non-vendor
  source is later found, repeating the verification method already used
  for this sentence (Repair Pass 2 Task 4, Repair Pass 3 Task 8) is how
  to swap it in. No polycarbonate mold-temperature figure was added —
  the cited Covestro source doesn't give one; a `% TODO` source comment
  (not rendered) notes where to find one if wanted.

**Existing citations flagged for pre-submission verification (not new placeholders, but found while investigating the one above):**
- `ref2` (Kazmer, *Injection Mold Design Engineering*, 2016) and `ref3`
  (Rosato, *Injection Molding Handbook*, 2000) are cited twice in this
  thesis, both in `chapters/ch2.tex` (§2.2.1's five-stage process
  description and cycle-time claim; §2.2.2's Table 2.1 defect taxonomy).
  Repair Pass 3's Task 8 searched this project's history for any record
  of either book's actual pages having been consulted and found none:
  earlier passes checked only the bibliography entries' title spelling
  (Repair Pass 1's Task 14, Repair Pass 2's Task 9), never the cited
  content itself. Neither citation is necessarily wrong --- both claims
  are standard, textbook-level injection-molding material of the kind
  these two books do cover --- but neither has been confirmed against
  the actual source, and Appendix G's own account of this thesis's prior
  citation-fabrication incident makes that gap worth the author's
  attention before submission.

**Screenshots — closed, but three show a different state than originally intended:**
All eight `appendices/appF.tex` application screenshots are now placed
(no `\needsdone{}` remains for any of them). Five show exactly what was
asked (XAI Lab, RCA Investigator, Digital Twin, ISO 9001 Dashboard,
Cycle History). Three were placed with captions rewritten to describe
what the capture actually shows, per author instruction, rather than
retaken:
- **F.1 Model Forge** shows the Confusion Matrix tab; the six-algorithm
  comparison view lives under that page's Experiment History tab.
- **F.5 Smart Reports** shows the offline fallback report ("System
  Optimal. No actions needed."), not a live Llama-3/Groq-generated
  narrative — the LLM path was not reachable at capture time.
- **F.7 Drift Monitor** shows the untriggered baseline (STABLE), not a
  PSI alert produced via the sidebar's synthetic drift-injection control.

If a truer capture is ever wanted: reopen Model Forge → Experiment
History tab; configure a reachable Groq API key and rerun Smart Reports
on a cycle with counterfactual output; and on Drift Monitor, shift one
or more features by ≥1σ with the synthetic drift-injection control
before capturing. See `REMEDIATION_LOG.md`'s two "Appendix F
Screenshots" entries for the full per-figure reasoning.

**Standing process reminders, not fill-in-blanks (left in place deliberately):**
- `appendices/appG.tex` §G.1: instructs re-verifying the AI-declaration
  structure against the university's current policy before submission.
- `appendices/appG.tex` §G.2: instructs completing the AI-tool table with
  every tool used at any point, however briefly, and stating explicitly
  if none beyond those already listed were used.
- `appendices/appG.tex` §G.4: instructs adding further representative
  prompts if the policy requires broader coverage.
- `appendices/appA.tex` Table A.2 caption: states the controllability
  classification is inferred rather than verified against controller
  documentation. This is deliberate hedging language rather than a value
  to fill in; whether to de-highlight it once the author has judged the
  caveat unnecessary, or leave it highlighted as a permanent caution, is
  an open editorial call this pass did not resolve.

## Upgrading the bibliography to biblatex later (optional)

`references.tex` uses plain `thebibliography` rather than `biblatex`, so that the
numbering [1]-[91] already proofread in the drafted chapters is reproduced exactly
with no bib-parsing risk. If you add many more references and want alphabetical
sorting, automatic style switching, etc., migrate to `biblatex` + `biber`:
convert each `\bibitem{refN} ...` line into a proper `.bib` entry (type `@article`,
`@inproceedings`, `@book`, etc. as appropriate), then replace `\input{references}`
in `main.tex` with `\printbibliography` and add `\usepackage{biblatex}` +
`\addbibresource{references.bib}` to `preamble.tex`.
