# Open Questions — Concise Thesis Version

Items found while reading the long version and writing `REVISION_PLAN.md`
that are genuinely ambiguous — not guessed at, raised here per the task's own
rule. See `REVISION_PLAN.md` §6 for full context on each.

## 1. Appendix B's three source-paper-only facts

Appendix B (deleted, its load-bearing content already duplicated in Ch.3
§3.4.3) contains three minor facts about the *source paper's* (Polenta et
al.) configuration that have no other home: gain-ratio minimal-gain value
0.01, "no pruning strategy", "confidence voting" as the ensemble's voting
rule. Not needed to reproduce this thesis's own model.

**Question:** drop them entirely, or fold into a one-sentence footnote in
§3.4.3?
**Recommendation:** drop — scikit-learn defaults are already stated as this
work's own configuration in the deviation table; these three facts describe
the source paper only.

## 2. How aggressively to cut the ProBayes external-validity probe

Old §5.5.3 (~1,800 words) is the one place in the plan where a genuine
empirical result — not a redundancy — gets shortened for space. It is placed
in Limitations because its own text says its precision does not support
treatment as a result, but it still carries four figures and a sweep table.

**Question:** how much should it be cut?
**Recommendation:** keep the headline reproduction-in-direction finding, the
what-reproduced/what-did-not distinction, the sweep table, and the
construct-validity caveat (design-point vs. cycle as unit of inference) in
full strength; cut the step-by-step narrative derivation of the
leave-one-experiment-out protocol to a compressed paragraph. Target ~500–600
words (from ~1,800), with every number that appears today still appearing.

## 3. Two pre-existing defects found in `thesis_latex/` while reading

- `appendices/appE.tex`: a pandoc-conversion artefact turned literal `[0]`,
  `[1]`, `[2]` Python array indices inside `verbatim` code blocks into
  `\cite{ref0}`, `\cite{ref1}`, `\cite{ref2}` — 8 instances, renders as
  broken literal text in the compiled PDF (lines 62, 70, 144, 175, 176, 177,
  227, 228).
- `chapters/ch3.tex` §3.2.2: says the correlation-heatmap figure is "shown
  as a heatmap in Chapter 4"; it is actually only embedded in Appendix A.

Both are corrected in `thesis_concise/` as part of the appendix merge and
cross-reference sweep (display/pointer defects, not results or claims).

**Question:** do you want the same two one-line corrections applied to
`thesis_latex/` separately? That tree is otherwise out of scope for this
task and I have not touched it.
