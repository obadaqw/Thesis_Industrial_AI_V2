# Revision Plan — Concise Thesis Version

This plan is the Phase 1 deliverable. It is based on a complete read of all six
chapters and all seven appendices of the long version (no section skimmed).
Nothing is edited yet. Baseline counts are in `REVISION_NOTES.md`.

---

## 1. Two findings that change how this plan reads

Before the redundancy map: two things the brief's own framing did not
anticipate, surfaced by reading every section in full rather than by title.

**(a) The "Evaluation Design (Ch.3) vs. Experimental Setup (Ch.4)" redundancy
named in the brief does not hold as stated.** Ch.3 §3.9 ("Evaluation Design")
defines metrics, protocols and conventions. Ch.4 §4.1 ("Experimental Setup")
is hardware/software environment, wall-clock runtimes, and a one-sentence
artefact-provenance pointer — it does not redefine any metric or protocol.
There is essentially nothing to cut here. Per the brief's own rule 4 ("if a
task's premise does not hold, say so and make no change"), this pairing is
**not** treated as a redundancy in the map below. The real redundancy
involving "Experimental Setup" is thinner and different: the "runs on a
CPU / costs ~0.48 s per cycle" fact is independently restated in four places
(Ch.3 architecture overview, Ch.4 §4.1.1, Ch.5 §5.3.1, Ch.6 concluding
remarks) — see item 3 in the map.

**(b) Two small pre-existing defects, in both versions, found while reading
closely (not introduced by this plan, not something to silently fix in
`thesis_latex/`):**
- `appendices/appE.tex` (Selected Code Listings), eight places: a pandoc
  conversion artefact turned literal `[0]`, `[1]`, `[2]` array indices inside
  `verbatim` code blocks into `\cite{ref0}`, `\cite{ref1}`, `\cite{ref2}`.
  Inside `verbatim` these do not expand as LaTeX commands — they render as
  the literal text `\cite{ref0}` in the compiled PDF, so every affected code
  listing currently prints broken Python. Lines 62, 70, 144, 175, 176, 177,
  227, 228.
- `chapters/ch3.tex` §3.2.2 states the correlation-heatmap figure is "shown
  as a heatmap in Chapter 4"; it is actually only embedded in Appendix A
  (§A.1). The pointer is wrong in the long version today.

Both are corrected in `thesis_concise/` as part of the appendix merge and the
cross-reference sweep (they are display/pointer defects, not results, numbers,
or claims, so correcting them does not touch the integrity rules). **You may
want the same two one-line fixes applied to `thesis_latex/` separately** —
flagging this per the task's own scope boundary rather than touching that
tree myself.

---

## 2. Redundancy map

One row per substance-level repeat found by reading the full text (not by
title-matching). "Keep" names where the authoritative version lives after
condensing; "cut" describes what shrinks or merges; "no cut" is also
reported, per rule 4, where a suspected redundancy turned out to be thin.

| # | Topic | Where it appears (old numbering) | Verified overlap | Disposition |
|---|---|---|---|---|
| 1 | RF hyperparameter provenance & deviation justification | Ch.3 §3.4.3 (full table + 5 deviation paragraphs); **Appendix B**, almost entirely | Appendix B is a near-complete re-exposition of §3.4.3: same table, same five deviations, same tree-depth check, same "not tuned" statement. Only new content in App.B: three minor source-paper facts (min gain 0.01, no pruning, confidence voting) not needed to reproduce *this* work. | **Delete Appendix B.** Keep §3.4.3's table and deviation notes (already reasonably tight) as the sole copy. The three minor facts are dropped — flagged as Open Question 1. |
| 2 | "Why self-validated counterfactuals overstate resolution" / the circularity mechanism | Ch.4 §4.5.1–4.5.2 (result + "characterising the gap"); Ch.5 §5.2.1 (near-full restatement of the same numbers before adding the measured-outcome mechanism) | §5.2.1 opens by re-deriving 95.24%/6.43%/88.81pp and the "criterion = objective" argument, already stated in §4.5.1–4.5.2, before contributing its one genuinely new idea (parameters are measured outcomes, not independently settable). | **Merge.** State the numbers once, attach the mechanism immediately after, in the merged chapter. No number or claim softened — the measured-outcome mechanism keeps full strength. |
| 3 | Ablation comparison: three findings restated as three "readings" | Ch.4 §4.5.3–§4.5.5 ("first/second/third observation", "where each method wins"); Ch.5 §5.2.2 ("Reading 1/2/3") | Both triples cover the *same three points* from the *same table*: (i) not attributable to SHAP/LIME, (ii) ablation nominally wins and this is unflattering, (iii) both rates are low. Phrased differently, argued identically. | **Merge into one discussion**, immediately after the comparison table. Keep the "unfavourable, not softened" framing exactly as strong. |
| 4 | ROC / threshold-tradeoff exchange rate | Ch.4 §4.2.5 (states the curve, the escapes/false-alarm trade at s≥0.45/0.50/0.65); Ch.5 §5.1.5 (restates the *same three threshold values and the same escape/false-alarm counts*, near-verbatim, to introduce the cost-ratio caveat) | Line-level duplicate: both passages give "$s\geq0.50$: 8/10 … $s\geq0.45$: 7/10, zero extra cost … $s\geq0.65$: 11/8" in almost the same words. | **Merge.** State the sweep once (as a result), attach the "statistical rate ≠ business decision" caveat directly after it. Nothing softened. |
| 5 | Comparison with the reference benchmark (Polenta et al.) | Ch.4 §4.2.6 (table + "not comparable" + "per-class profile matches"); Ch.5 §5.1.2 (same two claims, same numbers, interpretive framing added) | §5.1.2's "algorithm ranking reproduces" / "per-class profile matches closely" repeats §4.2.6's own content almost point for point. | **Merge.** One treatment: table + caveat + what-the-match-licenses, once. |
| 6 | Confusion matrix / error structure, including the escape count | Ch.4 §4.2.4 (block-diagonal, 8+10 errors, 4+4 escapes); Ch.5 §5.1.5 opening paragraphs (restates block-diagonal structure and the 4+4 escape split before moving to the threshold question) | Same structural description, same numbers, stated twice four sections apart. | **Merge** into one confusion-matrix-and-what-it-means treatment; the "should a deployment shift the threshold" question then flows directly into item 4's merged ROC discussion. |
| 7 | SHAP global ranking and its physical interpretation (why timings beat temperatures) | Ch.4 §4.3.1 (ranking, one interpretive paragraph on melt/mold already present); Ch.5 §5.1.3 (same ranking restated, same physical argument about packing/birefringence, more developed) | Ranking numbers and the "temperatures rank low because they barely vary" argument appear in both; Ch.5 develops the optics mechanism further and is the right home for the longer version. | **Merge**, keep Ch.5's fuller optics argument, drop Ch.4's shorter duplicate paragraph, result and interpretation now adjacent. |
| 8 | The melt/mold "channel that resists physical interpretation" finding | Ch.3 §3.2.7 (records the values and flags the channel); Ch.5 §5.1.4 (the finding itself — three lines of evidence); Ch.4 §4.8.8 (expert free-text corroboration, quoted again) | This one is **already correctly structured**, not a redundancy to remove: §3.2.7 states values only, §5.1.4 carries the argument, §4.8.8 reports the expert theme and explicitly defers interpretation to §5.1.4. Checked for double-statement of the argument itself — none found. | **No cut.** This finding is load-bearing and explicitly protected by the brief ("keep … exactly as strong"). Only cross-reference numbers change when sections renumber. |
| 9 | Expert sub-study over-reliance interpretation (C6 behavioural gap, Buçinca et al. citation) | Ch.4 §4.8.4–§4.8.6 (reports 70.8%/56.9%, session-position rise); Ch.5 §5.2.3 "Consequence 4" (restates the same two percentages and the same Parasuraman/Lee-See/Buçinca citations as interpretation) | Same two headline percentages and the same three citations appear in both places, once as "result" and once folded into "implications for XAI practice." | **Merge.** State the behavioural result once with its human-factors interpretation attached directly, instead of the citation apparatus reappearing a second time. |
| 10 | Limitations / threats to validity for the expert sub-study specifically | Ch.4 §4.8.9 "Threats to Validity" (7 items: statistical resolution, reconciliation-as-evidence, base-rate, construct mismatch, selection, presentation, experimenter effect); Ch.5 §5.4 L11 (repeats the sample-size/power point and the reconciliation point); Ch.5 §5.5.4 Construct Validity (repeats construct-mismatch point); Appendix C §C.8 (repeats four of the same five points, for appendix readers) | **Four separate locations** state overlapping subsets of the same ~5 limitation points (small-N/power; reconciliation-as-evidence; construct mismatch; base-rate; not-random-sample). | **Consolidate into the single new Limitations-and-Threats-to-Validity section** (see §4 structure below). Appendix C §C.8 is kept — it serves appendix-only readers and is already short — but trimmed to not re-derive numbers the main text gives in full. |
| 11 | "No GPU / CPU-only / ~0.48 s per cycle" feasibility claim | Ch.3 (implicit, architecture overview); Ch.4 §4.1.1 (states it with the environment table); Ch.5 §5.3.1 (restates "approximately 0.48 seconds… two orders of magnitude" almost word for word); Ch.6 concluding remarks ("without a GPU") | Same number, same framing, four places. | State the figure once in full (Ch.4's merged §4.1), everywhere else becomes a one-clause reference back to it. |
| 12 | Summary / "what this chapter found" sections | Ch.4 §4.9 ("Summary of Findings" + RQ table + "Result in One Paragraph"); Ch.5 §5.6 ("Summary", four-point argument) | These are two *different* chapters' summaries today (factual vs. interpretive) and legitimately distinct — but once Ch.4+Ch.5 merge into one chapter, they become **two summary sections inside the same chapter**. | **Merge into one closing summary** for the merged chapter (RQ table + one-paragraph result + the four-point argument, compressed). |
| 13 | Dataset description (parameter list, sample count, class counts) | Ch.2 §2.3.2 (Polenta-benchmark "Dataset" bullet: 13 parameters named, 1,451 samples, class counts); Ch.3 §3.2.1–§3.2.4 (the authoritative full specification, same facts) | Ch.2's bullet restates the parameter list and class counts that Ch.3 must state anyway, in full, for reproducibility. | Ch.3 stays full (it is the specification). **Trim Ch.2 §2.3.2's bullet to the minimum needed to describe the benchmark study**, pointing to §3.2 rather than re-listing all 13 parameters and all four class counts. |
| 14 | SHAP/LIME conceptual distinction re-explained | Ch.2 §2.4.2–§2.4.3 (what a SHAP value is, what a LIME coefficient is, literature-grounded); Ch.3 §3.5.3 "Rationale for the Hybrid Approach" (re-explains the same distinction at similar length before stating the division-of-labour design choice) | §3.5.3 re-teaches "a SHAP value is a contribution attribution… not a statement about intervention" and "a LIME coefficient is the slope of a local surrogate…", both already established in Ch.2. | **Condense §3.5.3** to the design decision itself (the quoted "SHAP selects which, LIME selects direction" box) plus one sentence pointing to §2.4.2–§2.4.3 for the grounding, instead of re-deriving it. |
| 15 | "Three alternatives considered and rejected" vs. the literature's own critique of self-validation | Ch.2 §2.7 (establishes self-validation is the norm and is unsound); Ch.3 §3.1.3 (re-states "a purely analytical study was rejected because §2.7 shows this argument already exists") | Minimal — §3.1.3 already uses a one-line pointer rather than re-arguing §2.7. Checked specifically because the brief flagged this pattern as a general risk. | **No cut** beyond general prose tightening; this one was already done correctly in the long version. |

---

## 3. Section-by-section traceability matrix

Every section and subsection of the long version, in document order. "Action"
is one of: **keep** (content unchanged beyond cross-refs), **condense**
(shortened, nothing substantive removed), **merge→X** (combined with another
section into X), **move→X**, **delete** (redundant content only — see map
above for where the surviving copy lives). Nothing is marked delete unless
its content survives in full elsewhere; that is checked in the "survives in"
column.

### Chapter 1 → new Chapter 1 (target ≤3,500 words; currently 3,470 — already inside budget, light edit only)

| Old § | Old title | Action | Survives in | New § |
|---|---|---|---|---|
| 1.1 | Background and Motivation | condense | Palestinian-sector paragraph trimmed to 2 sentences + pointer to §2.2 (new) | 1.1 |
| 1.2 | The Injection Molding Quality Problem | keep | — | 1.2 |
| 1.3 / 1.3.1 / 1.3.2 | Problem Statement / Problem 1 / Problem 2 | keep | — | 1.3 |
| 1.4 | Research Questions | keep | — | 1.4 |
| 1.5 / 1.5.1 / 1.5.2 / 1.5.3 | Objectives and Scope / Original Objectives / Correcting the Record / Scope | keep | — | 1.5 |
| 1.6 | Contributions | keep (cross-checked against new Ch.5 restatement — consistent) | — | 1.6 |
| 1.7 | Thesis Organization | **condense + rewrite** | reflects 5-chapter structure, merged Ch.4, re-lettered appendices | 1.7 |

### Chapter 2 → new Chapter 2 (target ≤10,000 words; currently 10,733 — trim ~700–1,000 words)

| Old § | Old title | Action | Survives in | New § |
|---|---|---|---|---|
| 2.1 / 2.1.1–2.1.3 | Review Approach (Rationale / Search Protocol / Structure) | keep, update §2.1.3's chapter-structure description | — | 2.1 |
| 2.2 / 2.2.1–2.2.5 | Injection Molding and Quality Challenges | keep in full | — | 2.2 |
| 2.3 / 2.3.1 | ML for Quality Prediction / Classification Approaches | keep | — | 2.3 |
| 2.3.2 | The Polenta et al. Benchmark | **condense** (dataset bullet trimmed, see map item 13) | full spec in new §3.2 | 2.3 |
| 2.3.3–2.3.5 | Deep Learning / Limitations of Accuracy-Only / Vision vs. Machine-Parameter | keep | — | 2.3 |
| 2.4 / 2.4.1–2.4.6 | Explainable AI (Taxonomy / SHAP / LIME / Counterfactual desiderata / XAI in QC / Gap) | keep in full | — | 2.4 |
| 2.5 / 2.5.1–2.5.5 | Root-Cause Analysis in Smart Manufacturing | keep in full | — | 2.5 |
| 2.6 / 2.6.1–2.6.3 | Quality 4.0 (Concept / ISO9001 & SPC / Concept Drift) | keep in full | — | 2.6 |
| 2.7 / 2.7.1–2.7.4 | The Validation of Explanations — pivotal section | **keep in full, zero cuts** | — | 2.7 |
| 2.8 / 2.8.1–2.8.4 | Research Gap and Positioning (Synthesis / Positioning table / Gap-response table / Statement of Contribution) | keep in full | — | 2.8 |

### Chapter 3 → new Chapter 3 (target ~8,000–9,000 words; currently 15,326 — cut ~40–45%)

| Old § | Old title | Action | Survives in | New § |
|---|---|---|---|---|
| 3.1 / 3.1.1 | Research Design / Design-Science Framing | keep (table 3.1 kept) | — | 3.1 |
| 3.1.2 | RQs and Their Methodological Consequences | **condense**: 5 separate paragraphs → one compact paragraph/table | — | 3.1 |
| 3.1.3 | Justification of the Quantitative, Artefact-Centred Approach | **condense** ~40% | — | 3.1 |
| 3.2.1–3.2.5 | Source/Provenance, Thirteen Parameters, Quality Classes, Class Distribution, Ethics | keep (near-full; these are the reproducibility backbone) | — | 3.2 |
| 3.2.6 + 3.2.7 | Product and Machine Context + Melt/Mold Channels as Recorded | **condense heavily** (~60% cut) per brief's own instruction: keep the headline findings (89–95% rated force; 25.6 °C differential, pointer forward), drop the full ENGEL spec table's secondary rows and the utilisation table's non-essential entries (full tables remain in Appendix A, not lost — see Appendix A row below) | Appendix A (full spec tables); new merged Ch.4 §4.2/§4.3 (the arguments) | 3.2 (folded as closing paragraphs, not two subsections) |
| 3.3 | Preprocessing Pipeline (4 steps) | **keep** — reproducibility-critical, no step dropped | — | 3.3 |
| 3.4.1 / 3.4.2 | Candidate Algorithms / Selection Protocol | keep | — | 3.4 |
| 3.4.3 | Hyperparameter Provenance and Deviation Analysis | **condense** ~35% (trim explanatory prose, keep table + all 5 deviation conclusions); **absorbs Appendix B** (deleted, see map item 1) | — | 3.4 |
| 3.4.4 | Why Cross-Validation Mean | keep (tighten repetition only) | — | 3.4 |
| 3.5.1 / 3.5.2 | SHAP TreeExplainer / LIME Tabular | keep (implementation-critical specifics: target class index 2, 2,000 samples) | — | 3.5 |
| 3.5.3 | Rationale for the Hybrid Approach | **condense** ~60% (map item 14) | SHAP/LIME grounding stays in Ch.2 §2.4.2–§2.4.3 | 3.5 |
| 3.5.4 | Caching and Computational Cost | keep (design rationale; distinct from Ch.4's *measured* cost) | — | 3.5 |
| 3.6.1 | Problem Formulation and Acceptance Criterion | keep, light trim only | — | 3.6 |
| 3.6.2 | Tier 1 | **keep in full** — every parameter (step 0.02, top-5, 150 iter) | — | 3.6 |
| 3.6.3 | Tier 2 | **keep in full** — every parameter (top-7, 15 neighbours) | — | 3.6 |
| 3.6.4 | Tier 3 / Tier 0 | **keep in full** | — | 3.6 |
| 3.6.5 | Physical Bound Enforcement | keep | — | 3.6 |
| 3.6.6 | The Independent MLP Verifier | **keep in full** — architecture, seed, three independence properties, leakage argument | — | 3.6 |
| 3.6.7 | The Centroid-Ablation Baseline | **keep in full** | — | 3.6 |
| 3.7.1 | ISO 9001 Process Capability Dashboard | **condense into single summary table + the one "ASSUMED limits" caveat** (brief's explicit instruction) | — | 3.7 (merged, no longer 7 subsections) |
| 3.7.2 | SQLite Traceability and Audit Log | condense into same summary table | — | 3.7 |
| 3.7.3 | Drift Monitoring — PSI and Page-Hinkley | condense into same table + keep the "synthetic baseline, not observed drift" caveat (load-bearing for Ch.4 drift results) | — | 3.7 |
| 3.7.4 | OEE Digital Twin | condense into same table | — | 3.7 |
| 3.7.5 | LLM-Generated Shift Reporting | condense into same table + keep "narration only, no hallucination risk in numbers" sentence | — | 3.7 |
| 3.7.6 | Operator Notification | condense into same table | — | 3.7 |
| 3.7.7 | Role-Based Access Control | condense into same table + keep "soft gate, not security control" sentence (load-bearing, cited in Ch.4/5 limitations) | — | 3.7 |
| 3.8.1 | Architecture Overview | **keep** (figure retained; one-paragraph critical-path description) | — | 3.8 |
| 3.8.2 | Technology Stack | keep (table) | — | 3.8 |
| 3.8.3 | Reproducibility | **condense** to a tight bullet list (seeds / persisted splits / pinned deps / non-overwriting / orchestration) | — | 3.8 |
| 3.8.4 | Testing Strategy | **condense** ~30% (keep every category, tighten prose) | — | 3.8 |
| 3.9.1 | Classification Metrics and Priority of Waste Recall | **keep in full** — only place this is defined | — | 3.9 |
| 3.9.2 | Counterfactual Metrics | **keep in full** (table of 5 metrics + desiderata mapping) | — | 3.9 |
| 3.9.3 | Independent Validation Protocol | **keep in full** | — | 3.9 |
| 3.9.4 | Statistical Testing | **keep in full** | — | 3.9 |
| 3.9.5 | Split Discipline | **keep in full** — the rule the headline result depends on | — | 3.9 |
| 3.9.6 | Expert Evaluation Sub-Study (design) | **condense** ~30%: design logic kept, full item-by-item instrument description trimmed to a pointer (Appendix C already has it verbatim) | Appendix C (unchanged) | 3.9 |
| 3.10 | Summary | keep, light trim | — | 3.10 |

### Chapter 4 (old) + Chapter 5 (old) → new Chapter 4 "Results and Discussion" (target ~15,000–17,000 words; currently 26,964 combined — cut ~40–44%)

This is the large structural change. Mapping is grouped by the new section
it lands in, since many old subsections interleave.

**New §4.1 Experimental Setup** ← old 4.1.1, 4.1.2, 4.1.3 — condense ~40% (environment table kept; runtime commentary trimmed; this is where the "CPU-only, ~0.48s/cycle" fact is now stated once in full, map item 11).

**New §4.2 Classification Performance and Interpretation** ← old 4.2.1 (Algorithm Comparison) + old 5.1.1 (Why RF Performs Well) *merged*; old 4.2.2 (Champion Test Performance, keep); old 4.2.3 (Per-Class P/R, keep); old 4.2.4 (Confusion Matrix) + old 5.1.5's opening (error structure restatement) *merged* (map item 6); old 4.2.5 (Threshold/ROC) + old 5.1.5's closing (exchange-rate restatement) *merged* (map item 4); old 4.2.6 (Comparison w/ Reference) + old 5.1.2 (Agreement w/ Reference) *merged* (map item 5).

**New §4.3 Explanation Results and What They Say About the Process** ← old 4.3.1 (Global SHAP) + old 5.1.3 (What SHAP Says) *merged, map item 7*; old 4.3.2 (Agreement w/ Independent Methods, keep); old 5.1.4 (Channel That Resists Interpretation) **kept in full strength, no softening** (map item 8 — not a redundancy, a load-bearing finding); old 4.3.3 (Local Explanations/Agreement, keep); old 4.3.4 (Computational Cost, condensed per map item 11).

**New §4.4 Counterfactual RCA Results** ← old 4.4.1–4.4.4 (Resolution Rates, Tier Activation, Most-Adjusted Parameters, Worked Example) — keep, tighten prose ~15–20%, no number cut.

**New §4.5 Independent Validation and the Circularity Finding** ← old 4.5.1 (Validator Confirmation Rates) + old 5.2.1 (Why Self-Validated CFs Overstate) *merged, map item 2*; old 4.5.2 (Characterising the Gap, keep, figure retained); old 4.5.3 (Comparison vs. Ablation) + old 5.2.2 (Why Ablation Generalises) *merged, map item 3*; old 4.5.4 (Statistical Significance, keep in full — exact p-values, contingency tables); old 4.5.5 (Where Each Method Wins) + old 5.2.3 (Implications for XAI Practice) *merged, tightened, keep all four consequences*; old 5.2.4 (What a Defensible Protocol Requires, **keep in full** — the Level 0–3 taxonomy is a distinct contribution); old 5.2.5 (Recipes as Hypotheses, **keep in full** — the thesis's stated "practical payload").

**New §4.6 Tier Cascade Sensitivity and the Operating Point** ← old 4.6.1 (Threshold Sweep, keep tables in full); old 4.6.2 (Iteration-Budget Sweep, keep in full); old 4.6.3 (Implications for Operating Point) + old 5.3.3 (Choosing an Operating Point) *merged* — candidate-operating-points table and the appropriate-reliance argument combined, not restated twice.

**New §4.7 Drift Detection Validation** ← old 4.7, keep, trim ~15%.

**New §4.8 Expert Evaluation: Results and Interpretation** ← old 4.8.1–4.8.8 (Participants, Instrument pointer, Card Provenance, Analysis, Case Ratings, Behavioural Intention, Session-Position, Explanation/Trust/Adoption, Free-Text) kept, with old 5.2.3's "Consequence 4" over-reliance discussion (Parasuraman/Lee-See/Buçinca) *merged in directly after the C6 result* (map item 9) instead of restated later; old 4.8.9 (expert-study Threats to Validity) **moved** into new §4.10 (map item 10).

**New §4.9 Practical Implications for Palestinian Manufacturing** ← old 5.3.1 (Computational/Capital Feasibility, condensed — runtime number now just cross-referenced to §4.1), 5.3.2 (Real Barrier: Supervision), 5.3.4 (ISO 9001 Alignment and Caveat, keep Cp/Cpk figures in full), 5.3.5 (Operators, Training, Knowledge Transfer), 5.3.6 (Recommendations Below Resolution/Beyond Tolerance) — all kept, light trim only, this is largely non-duplicated discussion content.

**New §4.10 Limitations and Threats to Validity** ← old 5.4 (L1–L12, kept as the backbone, since already well organised) + old 5.5.1 (Internal Validity) + old 5.5.2 (External Validity) + old 5.5.3 (**ProBayes bounded probe — condensed significantly, see Open Question 2**, headline finding and the two tables kept, narrative derivation cut) + old 5.5.4 (Construct Validity) + old 5.5.5 (Conclusion Validity) + old 4.8.9 (expert-study threats, folded in) — **consolidated per map item 10**, each point stated once.

**New §4.11 Summary** ← old 4.9 (Summary of Findings: RQ table + Result-in-One-Paragraph) + old 5.6 (Summary: four-point argument) *merged, map item 12*.

### Chapter 6 (old) → new Chapter 5 "Conclusion and Future Work" (target ≤3,000 words; currently 4,318 — cut ~30%)

| Old § | Old title | Action | New § |
|---|---|---|---|
| 6.1 | Summary of the Research | **condense ~50%** — detailed version now lives in new §4.11 | 5.1 |
| 6.2 / RQ1–RQ5 | Answers to the Research Questions | **condense ~30%** (RQ4 kept closest to full length as the central finding; RQ1/2/3/5 trimmed to answer + implication, numbers cross-referenced to §4.11's table rather than re-derived) | 5.2 |
| 6.3 | Contributions Revisited (table + 8 contributions) | keep, light tightening ~10% | 5.3 |
| 6.4 | Future Work (F1–F10) | **condense ~20%** (F7's embedded power-analysis paragraph trimmed, recommendation kept) | 5.4 |
| 6.5 | Concluding Remarks | **keep** — thesis's rhetorical closer | 5.5 |

### Appendices

| Old | Title | Action | New |
|---|---|---|---|
| A | Specification of the Thirteen Process Parameters | **keep unchanged**, fix cross-refs only | A |
| B | Hyperparameter Provenance and Deviation Analysis | **delete** (map item 1; content fully absorbed into new §3.4) | — |
| C | Expert Evaluation Questionnaire Instrument | **keep unchanged**, fix cross-refs, §C.8 trimmed slightly to not re-derive numbers the main text now states once (map item 10) | B |
| D | Artefact Index | **merge** into new Appendix C, §C.1 | C.1 |
| E | Selected Code Listings | **merge** into new Appendix C, §C.2; **fix the 8-instance `\cite{refN}` → `[N]` bug** (section 1b) | C.2 |
| F | Application Screenshots | **keep unchanged**, fix cross-refs only | D |
| G | Declaration of AI Tool Use | **keep unchanged** + **add one dated line** noting the concise version was prepared, same disclosure standard as existing text | E |

---

## 4. Proposed new structure with word budgets

| Chapter | Target words (body text) | Current combined words | Cut needed |
|---|---:|---:|---:|
| 1. Introduction | ≤3,500 | 3,470 | none (already inside budget) |
| 2. Literature Review | ≤10,000 | 10,733 | ~7–9% |
| 3. Methodology | 8,000–9,000 | 15,326 | ~42–48% |
| 4. Results and Discussion | 15,000–17,000 | 26,964 (old Ch.4+5) | ~37–44% |
| 5. Conclusion and Future Work | ≤3,000 | 4,318 | ~30% |
| **Body total** | **~39,500–42,500** | **60,811** | **~30–35%** |

This lands inside the brief's 38,000–42,000 target. It is achievable without
losing a methodological step, because the single largest cut (Appendix B,
~1,270 words, zero net loss) and the second-largest (the four-way limitations
consolidation + the ablation/circularity three-way merges in the new Ch.4,
collectively several thousand words) are both pure redundancy removal, not
compression of unique content. The ProBayes probe (Open Question 2) is the
one place a real empirical result gets shortened rather than de-duplicated —
flagged for your decision below.

Appendices: A, C (old C), D (old F), E (old G) keep their word counts
essentially unchanged (cross-refs only). New Appendix C (merged D+E) keeps
nearly all of both (artefact index + code listings serve different readers,
overlap was minimal on inspection) — estimated ~2,700 words against the
combined old 2,894, i.e. a trim of under 10%, from removing a handful of
duplicate file-purpose sentences between the two.

---

## 5. Figures and tables plan

**General rule:** every figure and table not listed below is **kept,
unchanged, renumbered only** as its containing section renumbers. This
covers all 10 Ch.1/Ch.2 conceptual figures, all of Ch.3's figures and tables,
all of Appendix A/C/D(new)/F(old)/G(old)'s figures and tables, and the large
majority of Ch.4/Ch.5's result tables and figures (nothing that carries a
measured result is dropped — per your explicit instruction).

**Figures/tables with real action**, because their containing sections merge
or their source section is deleted:

| Asset | Old location | Action | Reason |
|---|---|---|---|
| Table 3.4 (hyperparameter mapping) | Ch.3 §3.4.3 | **keep, becomes the sole copy** | Table B.1 (Appendix B) was an identical duplicate — dropped, not this one |
| Table 3.5 (configured vs. realised tree depth) | Ch.3 §3.4.3 | **keep, sole copy** | Table B.2 (Appendix B) was an identical duplicate — dropped |
| Table 3.6 (six-algorithm comparison) | Ch.3 §3.4.4 | **keep, sole copy** | Table B.3 (Appendix B) was an identical duplicate — dropped |
| fig_ch4_confusion_matrix_test + Table 4.6 | Ch.4 §4.2.4 | **keep, now paired directly with the error-structure discussion merged from old Ch.5 §5.1.5** | map item 6 |
| fig_ch4_roc_curves + Table (threshold tradeoff) | Ch.4 §4.2.5 | **keep, now paired directly with the exchange-rate discussion merged from old Ch.5 §5.1.5** | map item 4 |
| fig_ch4_per_class_vs_baseline + Table 4.7 | Ch.4 §4.2.6 | **keep, sole copy of the reference-comparison figure/table** (old Ch.5 §5.1.2 had no figure of its own — text only) | map item 5 |
| fig_ch5_unjustified_counterfactual | old Ch.5 §5.2.1 | **keep**, now appears in merged §4.5 | — |
| Table 4.18/4.19/4.19b (method comparison, McNemar) | Ch.4 §4.5.3–4.5.4 | **keep, sole copy** — old Ch.5 §5.2.2 cited these numbers in prose with no table of its own | map item 3 |
| Table 5.1 (candidate operating points) | old Ch.5 §5.3.3 | **keep**, now appears in merged §4.6 | — |
| fig_probayes_structure, fig_probayes_gap, fig_probayes_sweep, fig_probayes_design_points, Table "probayes-sweep" | old Ch.5 §5.5.3 | **keep all**, prose around them shortened (Open Question 2) | no figure or table value is measured-result material that should be dropped |
| Table 4.25 (expert C1–C5 Likert) + fig_ch4_expert_c1c5_diverging | Ch.4 §4.8.4 | **keep, sole copy** | — |
| Table 6-1 (contribution correspondence) | old Ch.6 §6.3 | **keep, renumbers to new Ch.5** | — |
| Table B.1, B.2, B.3 | **Appendix B** | **drop (duplicates of Table 3.4/3.5/3.6 above)** | Appendix B deleted |
| Table D-1 … D-7 (artefact index tables) | Appendix D | **keep, move into new Appendix C §C.1** | appendix merge |
| 8 code listings (E.1–E.8) | Appendix E | **keep, move into new Appendix C §C.2**, 8-instance `\cite{refN}`→`[N]` bug fixed | appendix merge |

---

## 6. Open questions (your decision needed before or during Phase 2)

1. **Appendix B's three source-paper-only facts** (gain-ratio minimal-gain
   value 0.01, "no pruning strategy", "confidence voting" as the ensemble's
   voting rule) are not needed to reproduce this thesis's own model (which
   uses scikit-learn defaults for voting/pruning) and have no other home once
   Appendix B is deleted. **Drop them, or fold into a one-sentence footnote
   in §3.4.3?** Recommendation: drop — they describe the *source paper's*
   configuration, already fully captured by the deviation table's "Polenta
   et al." column.

2. **The ProBayes external-validity probe (old §5.5.3) is unusually long**
   (~1,800 words) for a result explicitly placed in the limitations section
   because "its precision does not support treatment as a result." It is
   also the one place in this plan where a genuine empirical finding (not a
   redundancy) gets shortened for space rather than merged. **How much should
   it be cut?** Recommendation: keep the headline reproduction-in-direction
   finding, the "what reproduced / what did not" distinction, the sweep
   table, and the construct-validity caveat (design-point vs. cycle as the
   unit of inference) in full strength; cut the step-by-step narrative
   derivation of the leave-one-experiment-out protocol to a compressed
   paragraph. Target: ~500–600 words, a cut of about two-thirds, with every
   number that appears today still appearing.

3. **Two pre-existing defects found in `thesis_latex/` while reading** (the
   8-instance `\cite{refN}` verbatim bug in Appendix E, and the "shown in
   Chapter 4" pointer in §3.2.2 that should say Appendix A). Both are
   corrected in `thesis_concise/` as part of this plan. **Do you want the
   same two corrections applied to `thesis_latex/` as a separate, explicit
   edit** (outside this task's scope as written, since that tree is meant to
   stay untouched)?

---

## 7. What Phase 2 will NOT touch

Per the integrity rules: no number, table value, p-value, confidence
interval, or stated finding changes anywhere in this plan. The circularity
finding, the centroid-ablation comparison, the McNemar results, and every
item in the Limitations section keep their full strength — several are
explicitly *merged for brevity*, none is *softened*. Every reference that
remains cited after condensing stays cited; none is newly added. Nothing in
`src/`, `data/`, `models/`, `scripts/`, or `thesis_assets/data/` is touched.
`thesis_latex/` is not touched (confirmed again at the end of Phase 3 with
`git diff --stat`).
