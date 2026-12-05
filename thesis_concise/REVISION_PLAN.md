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
- `appendices/appE.tex` (Selected Code Listings), ten places (recounted on a
  second pass — the original scan undercounted by two): a pandoc conversion
  artefact turned literal `[0]`, `[1]`, `[2]` array indices inside `verbatim`
  code blocks into `\cite{ref0}`, `\cite{ref1}`, `\cite{ref2}`. Inside
  `verbatim` these do not expand as LaTeX commands — they render as the
  literal text `\cite{ref0}` in the compiled PDF, so every affected code
  listing currently prints broken Python. Lines 62, 63, 70, 144, 175, 176,
  177, 178, 227, 228.
- `chapters/ch3.tex` §3.2.2 states the correlation-heatmap figure is "shown
  as a heatmap in Chapter 4" and the descriptive-statistics table is
  "tabulated in Appendix B"; both are actually only in Appendix A (§A.1). The
  pointer was wrong in the long version on both counts.

**Resolved (Open Question 3, your decision): both fixed in `thesis_latex/`
directly**, as a separate commit on `main` (`1ceb8a5`), tag `long-version-234p`
left unmoved. Recompiled clean: 234 pages, 0 errors/undefined/multiply-defined,
unchanged otherwise. The identical defect in `thesis_concise/appendices/appE.tex`
is fixed as part of the Appendix D+E merge in Phase 2 (not yet done — that
step comes after Ch.3 and the merged Ch.4, per your review checkpoints); the
identical `ch3.tex` pointer is fixed in Ch.3's own edit pass below.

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
| 10 | Limitations / threats to validity for the expert sub-study specifically | Ch.4 §4.8.9 "Threats to Validity" (7 items: statistical resolution, reconciliation-as-evidence, base-rate, construct mismatch, selection, presentation, experimenter effect); Ch.5 §5.4 L11 (repeats the sample-size/power point and the reconciliation point); Ch.5 §5.5.4 Construct Validity (repeats construct-mismatch point); Appendix C §C.8 (repeats four of the same five points, for appendix readers) | **Four separate locations** state overlapping subsets of the same ~5 limitation points (small-N/power; reconciliation-as-evidence; construct mismatch; base-rate; not-random-sample). | **Consolidate into the single new Limitations-and-Threats-to-Validity section** (see §4 structure below). **Appendix C §C.8 stays completely unchanged, per your instruction** — the merged §4.10 points to it rather than restating or trimming it. |
| 11 | "No GPU / CPU-only / ~0.48 s per cycle" feasibility claim | Ch.3 (implicit, architecture overview); Ch.4 §4.1.1 (states it with the environment table); Ch.5 §5.3.1 (restates "approximately 0.48 seconds… two orders of magnitude" almost word for word); Ch.6 concluding remarks ("without a GPU") | Same number, same framing, four places. | State the figure once in full (Ch.4's merged §4.1), everywhere else becomes a one-clause reference back to it. |
| 12 | Summary / "what this chapter found" sections | Ch.4 §4.9 ("Summary of Findings" + RQ table + "Result in One Paragraph"); Ch.5 §5.6 ("Summary", four-point argument) | These are two *different* chapters' summaries today (factual vs. interpretive) and legitimately distinct — but once Ch.4+Ch.5 merge into one chapter, they become **two summary sections inside the same chapter**. | **Merge into one closing summary** for the merged chapter (RQ table + one-paragraph result + the four-point argument, compressed). |
| 13 | Dataset description (parameter list, sample count, class counts) | Ch.2 §2.3.2 (Polenta-benchmark "Dataset" bullet: 13 parameters named, 1,451 samples, class counts); Ch.3 §3.2.1–§3.2.4 (the authoritative full specification, same facts) | Ch.2's bullet restates the parameter list and class counts that Ch.3 must state anyway, in full, for reproducibility. | Ch.3 stays full (it is the specification). **Trim Ch.2 §2.3.2's bullet to the minimum needed to describe the benchmark study**, pointing to §3.2 rather than re-listing all 13 parameters and all four class counts. |
| 14 | SHAP/LIME conceptual distinction re-explained | Ch.2 §2.4.2–§2.4.3 (what a SHAP value is, what a LIME coefficient is, literature-grounded); Ch.3 §3.5.3 "Rationale for the Hybrid Approach" (re-explains the same distinction at similar length before stating the division-of-labour design choice) | §3.5.3 re-teaches "a SHAP value is a contribution attribution… not a statement about intervention" and "a LIME coefficient is the slope of a local surrogate…", both already established in Ch.2. | **Condense §3.5.3** to the design decision itself (the quoted "SHAP selects which, LIME selects direction" box) plus one sentence pointing to §2.4.2–§2.4.3 for the grounding, instead of re-deriving it. |
| 15 | "Three alternatives considered and rejected" vs. the literature's own critique of self-validation | Ch.2 §2.7 (establishes self-validation is the norm and is unsound); Ch.3 §3.1.3 (re-states "a purely analytical study was rejected because §2.7 shows this argument already exists") | Minimal — §3.1.3 already uses a one-line pointer rather than re-arguing §2.7. Checked specifically because the brief flagged this pattern as a general risk. | **No cut** beyond general prose tightening; this one was already done correctly in the long version. |

### 2.1 Chapter 3 ↔ Chapter 4/5 redundancy (the supervisors' main point)

Rule applied from here on: **Ch.3 states what was done and every parameter
needed to reproduce it; justification belongs in Ch.2; interpretation
belongs in the merged Ch.4; each argument appears once.** The items below
were not caught by title-matching — found by re-reading Ch.3 against the
merged Ch.4/5 content with this rule in mind.

| # | Topic | Where it appears | Verified overlap | Disposition |
|---|---|---|---|---|
| 16 | "Interpretation of a non-significant result" | Ch.3 §3.9.4 Statistical Testing (an embedded ~150-word passage, not its own heading) | This passage pre-interprets what the McNemar non-significance *means* for the circularity/ablation argument — exactly the content that belongs in the merged §4.5, and the passage itself says so ("§4.5.4 and §5.2 state the conclusion in precisely those terms"). | **Move to new §4.5.4.** Ch.3 §3.9.4 keeps one sentence: that a non-significant result is interpreted with care and the full argument is in §4.5. |
| 17 | Independent MLP verifier: leakage/circularity argument | Ch.3 §3.6.6 (architecture + seed + three independence properties + the argument for *why* independence matters to circularity) | The "why this prevents circularity" argument is interpretation, not implementation; it duplicates the mechanism given in merged §4.5.1 (old 4.5.1/5.2.1). The architecture, seed, and the three independence properties themselves are implementation facts and are not duplicated anywhere. | **Split.** Ch.3 §3.6.6 keeps a short list (architecture, seed=7, the three independence properties, stated not argued). The circularity argument moves to §4.5.1. |
| 18 | Problem formulation / acceptance-criterion rationale | Ch.3 §3.6.1 ("why a margin above 0.5" discussion) | Partly procedure (the 0.55 threshold, the P(Acceptable)+P(Target) formulation — keep), partly an argument about what the threshold choice implies, which belongs with the interpretation in §4.5 or §4.6. | **Reduce to procedure + pointer.** State the formulation and the threshold value; move the implication discussion to §4.6 (operating-point choice) where it is already argued in full. |
| 19 | Counterfactual metrics ↔ desiderata | Ch.3 §3.9.2 Counterfactual Metrics (re-derives *why* each metric maps to a desideratum); Ch.2 §2.4.4 Counterfactual Explanations and Desiderata (establishes the desiderata from the literature) | §3.9.2 re-argues the literature grounding already given in §2.4.4 before stating which metric operationalises which desideratum. | **Reduce to procedure + pointer.** Ch.3 states the mapping (metric → desideratum, one line each) and the exact computation; the literature argument for *why* these are the right desiderata stays solely in §2.4.4. |
| 20 | Why the cross-validation mean, not single-split accuracy | Ch.3 §3.4.4 (general argument: variance, selection bias, Cawley & Talbot) | The general argument is also the basis for §3.9.5 Split Discipline's reporting rule, and is exercised (not re-argued) throughout merged Ch.4. §3.4.4 currently re-derives the full variance/bias argument at model-selection time even though §3.9.5 restates and operationalises the same citation. | **Reduce to procedure + pointer.** State that the CV mean is used because it is the less optimistic, less selection-biased estimator, cite Cawley & Talbot once, and point to §3.9.5 for the operational rule this licenses. |
| 21 | Preprocessing pipeline prose | Ch.3 §3.3 | Checked against Ch.4/5 — **no duplication found.** This is not a redundancy; it is reformatted into a compact steps table for density, per instruction, because it is a reproducibility-critical sequence that reads faster as a table than as prose. | **Reformat, not cut for dedup.** Every step and parameter stays. |
| 22 | Design-science framing / RQ-to-method mapping | Ch.3 §3.1.1–§3.1.2 | Checked against Ch.1 §1.4 and against merged Ch.4's organisation — thin overlap only (Ch.4's section order happens to follow the RQs, it does not re-argue the mapping). **Not a redundancy** in the same sense as the items above. | **Condense for density, not dedup** — reduce to the design-science table, the RQ→method mapping as a compact table rather than five paragraphs, and a one-line pointer where §1.4 already states the RQ. |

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

### Chapter 2 → new Chapter 2 (per your instruction: apply only the dataset-bullet trim, map item 13; no forced ceiling — currently 10,733, projected ~10,350–10,450)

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

### Chapter 3 → new Chapter 3 (target 8,000–9,000 words)

**Per-subsection word budget.** "Now" is this subsection's current combined
(text+headers+captions) word count, measured directly with
`texcount -sub=subsection`, not estimated from the whole chapter. "Planned"
is this plan's target after the actions in the "Action" column. Totals below
were checked to add up — this table replaces the version you flagged, which
implied ~12,000 words from its own stated per-section actions.

| Old § | Old title | Now | Planned | Action |
|---|---|---:|---:|---|
| 3.1.1 | Design-Science Framing | 303 | 250 | keep table 3.1, light trim |
| 3.1.2 | RQs and Methodological Consequences | 304 | 150 | **condense for density** (map item 22): 5 paragraphs → one compact table, pointer to §1.4 |
| 3.1.3 | Justification of the Quantitative Approach | 236 | 120 | condense ~50% |
| **§3.1 total** | | **843** | **523** | |
| 3.2.1 | Source and Provenance | 317 | 280 | light trim |
| 3.2.2 | The Thirteen Process Parameters | 460 | 400 | keep table, trim prose; fix the "Appendix B / Chapter 4" pointer → Appendix A (both) |
| 3.2.3 | Quality Classes and Conformance | 436 | 380 | keep, light trim |
| 3.2.4 | Class Distribution and Balance | 316 | 260 | keep, light trim |
| 3.2.5 | Ethical Considerations and Data Licensing | 315 | 220 | light trim |
| 3.2.6+3.2.7 | Product/Machine Context + Melt/Mold Channels | 756 | 180 | **condense heavily** (~76% cut): headline findings only (89–95% rated force; the differential), full tables stay in Appendix A, the argument moves to merged §4.2/§4.3 |
| **§3.2 total** | | **2,600** | **1,720** | |
| 3.3 | Preprocessing Pipeline | 668 | 320 | **reformat as a compact steps table** (map item 21) — every step and parameter kept, prose cut |
| 3.4.1 | Candidate Algorithms | 237 | 200 | light trim |
| 3.4.2 | Selection Protocol | 168 | 150 | light trim |
| 3.4.3 | Hyperparameter Provenance and Deviation Analysis | 786 | 460 | condense ~40%, **absorbs Appendix B** (map item 1); table + all 5 deviation conclusions kept |
| 3.4.4 | Why Cross-Validation Mean | 447 | 180 | **reduce to procedure + pointer** (map item 20): state the rule, cite Cawley & Talbot once, point to §3.9.5 |
| **§3.4 total** | | **1,638** | **990** | |
| 3.5 (intro) | — | 68 | 50 | — |
| 3.5.1 | SHAP TreeExplainer | 332 | 270 | keep (target class index 2, 2,000 samples) |
| 3.5.2 | LIME Tabular | 195 | 160 | keep |
| 3.5.3 | Rationale for the Hybrid Approach | 346 | 140 | condense ~60% (map item 14) |
| 3.5.4 | Caching and Computational Cost | 223 | 170 | keep (design rationale, distinct from §4.3's *measured* cost) |
| **§3.5 total** | | **1,164** | **790** | |
| 3.6 (intro) | — | 34 | 30 | — |
| 3.6.1 | Problem Formulation and Acceptance Criterion | 577 | 220 | **reduce to procedure + pointer** (map item 18): keep the 0.55 threshold and formulation, move the implication discussion to §4.6 |
| 3.6.2 | Tier 1 | 388 | 320 | **keep every parameter** (step 0.02, top-5, 150 iterations), trim prose only |
| 3.6.3 | Tier 2 | 279 | 220 | **keep every parameter** (top-7, 15 neighbours), trim prose only |
| 3.6.4 | Tier 3 / Tier 0 | 386 | 320 | **keep every parameter**, trim prose only |
| 3.6.5 | Physical Bound Enforcement | 266 | 200 | keep |
| 3.6.6 | The Independent MLP Verifier | 665 | 220 | **split** (map item 17): short list — architecture, seed = 7, the three independence properties, stated not argued. Leakage/circularity argument moves to §4.5.1. |
| 3.6.7 | The Centroid-Ablation Baseline | 436 | 350 | **keep every parameter** (k = 15, top-7), trim prose only |
| **§3.6 total** | | **3,031** | **1,880** | |
| 3.7 (all 7 subsections) | ISO Dashboard, SQLite, Drift, OEE Twin, LLM Reporting, Notification, RBAC | 1,659 | 280 | **single summary table** (module / purpose / method) + the three load-bearing caveats (ISO limits assumed, drift baseline synthetic, RBAC is a soft gate) |
| 3.8.1 | Architecture Overview | 359 | 240 | keep figure, condense prose |
| 3.8.2 | Technology Stack | 115 | 110 | keep table |
| 3.8.3 | Reproducibility | 326 | 170 | condense to tight bullets |
| 3.8.4 | Testing Strategy | 283 | 170 | condense ~40% |
| **§3.8 total** | | **1,085** | **690** | |
| 3.9 (intro) | — | 3 | 3 | — |
| 3.9.1 | Classification Metrics and Priority of Waste Recall | 420 | 360 | **keep in full** — only place this is defined |
| 3.9.2 | Counterfactual Metrics | 326 | 180 | **reduce to procedure + pointer** (map item 19): mapping table kept, literature argument stays solely in §2.4.4 |
| 3.9.3 | Independent Validation Protocol | 339 | 280 | **keep in full** |
| 3.9.4 | Statistical Testing | 327 | 200 | **move** the "Interpretation of a non-significant result" passage (~150 words) to §4.5.4 (map item 16); one sentence stays here |
| 3.9.5 | Split Discipline | 272 | 220 | **keep in full** — the rule the headline result depends on |
| 3.9.6 | Expert Evaluation Sub-Study (design) | 570 | 320 | condense ~44%, pointer to Appendix C for the item-by-item instrument |
| **§3.9 total** | | **2,257** | **1,563** | |
| 3.10 | Summary | 365 | 130 | light-touch summary only |
| Chapter header | — | ~5 | ~5 | — |
| **Chapter 3 total** | | **15,326** | **~8,890** | **~42% cut** |

Row sums checked by hand: 523+1,720+320+990+790+1,880+280+690+1,563+130+5 = **8,891**
(the previous table stated 8,810, a transcription error against its own row
sums — corrected). Falls inside the 8,000–9,000 target with margin. Every
algorithm parameter
(thresholds, step size, iteration caps, k, top-k, seeds, split sizes) is
explicitly retained per your instruction — the cuts come from prose, repeated
rationale, and the Ch.3↔Ch.4/5 redundancies in §2.1, not from reproducibility
content.

### Chapter 4 (old) + Chapter 5 (old) → new Chapter 4 "Results and Discussion" (target 15,000–17,000 words)

**What was wrong with the previous table, found and fixed.** You were
right that the "Now" column summed to 23,078, not 26,964 — a 3,886-word
gap. Rebuilding it from the raw `texcount -sub=subsection` rows (every
header and every subsection in both files, not re-estimated) found three
causes:

1. **`ch5.tex`'s own chapter-opening paragraph (171 words, lines 1–6)** —
   "Chapter 4 reported what the system does. This chapter asks what those
   results mean..." plus a roadmap of old §5.1–§5.5 — was never assigned to
   any row. It is pure signposting made obsolete by the merge (there is no
   longer a chapter boundary to bridge), so it is **cut**, not moved; a
   short remnant (one sentence) folds into the new chapter's own opening.
2. **§5.2.3 "Implications for XAI Practice" (918 words) was described as
   split between §4.5 and §4.8 in the narrative but never actually added
   into either row's total** — so its 918 words were missing from the sum
   entirely. Reading the subsection (lines 147–163) to find the real
   boundary rather than guessing: Consequences 1–3 (lines 147–153, resolution
   rate/desiderata/operating-point — these generalise the ablation finding)
   run to ~365 of the 918 words and belong with §4.5; the fourth consequence
   (lines 155–163, the Parasuraman/Lee-See/Buçinca over-reliance argument
   and the C6 figures) runs to ~553 words and belongs with §4.8. Both are
   now explicit rows below.
3. **Content moved out of Ch.3 was described in Ch.3's "Action" column but
   never added into the receiving section's Ch.4 total** — specifically
   §3.6.1's threshold-implication discussion (→ §4.6), §3.6.6's leakage/
   circularity argument (→ §4.5.1, map item 17), and §3.9.4's
   non-significant-result interpretation (→ §4.5.4, map item 16). These are
   now explicit rows too.

The remainder of the gap was plain arithmetic error in the first table's
per-row sums, corrected by recomputing every row directly from the raw
subsection counts below rather than estimating.

**Now** sums the current combined word count of every old subsection (and,
where flagged, the relevant fraction of a split subsection or moved-in Ch.3
content) feeding that new section. **Planned** is this plan's target.

| New § | Feeds from (old) | Now | Planned | Key action |
|---|---|---:|---:|---|
| 4.0 Chapter opening | ch4 ch.-opening (183) + ch5 ch.-opening (171, cut — see cause 1) | 354 | 100 | mostly cut; one sentence survives |
| 4.1 Experimental Setup | 4.1.1–4.1.3 (+ header 3) | 437 | 240 | condense ~45%; states "CPU-only, ~0.48s/cycle" once in full (map item 11) |
| 4.2 Classification Performance and Interpretation | 4.2.1–4.2.6 (+ header 3), 5.1.1, 5.1.2, 5.1.5 (+ header 5) | 3,445 | 1,850 | merges map items 4, 5, 6; RF-wins rationale (5.1.1) folded into algorithm comparison |
| 4.3 Explanation Results and What They Say | 4.3.1–4.3.4 (+ header 4), 5.1.3, 5.1.4 | 2,983 | 1,900 | merges map item 7; **5.1.4 (melt/mold channel finding) kept at full strength, map item 8** |
| 4.4 Counterfactual RCA Results | 4.4.1–4.4.4 (+ header 34) | 1,725 | 1,300 | tighten prose only, no number cut |
| 4.5 Independent Validation and the Circularity Finding | 4.5.1–4.5.5 (+ header 51), 5.2.1, 5.2.2, 5.2.3-part-A (~365, cause 2), 5.2.4, 5.2.5 (+ header 4); **+ moved-in from §3.6.6 leakage argument (~200, map 17) and §3.9.4 non-sig. interpretation (~150, map 16)** | 5,643 | 3,650 | merges map items 2, 3; **5.2.4 defensible-protocol taxonomy (592→~540) and 5.2.5 recipes-as-hypotheses (595→~540) kept at full strength** |
| 4.6 Tier Cascade Sensitivity and the Operating Point | 4.6.1–4.6.3 (+ header 94), 5.3.3; **+ moved-in from §3.6.1 threshold-implication discussion (~160, map 18)** | 1,982 | 1,250 | sweep tables kept in full; operating-point discussion merged once |
| 4.7 Drift Detection Validation | old 4.7 | 710 | 550 | light trim |
| 4.8 Expert Evaluation: Results and Interpretation | 4.8.1–4.8.8 (+ header 69), 5.2.3-part-B (~553, cause 2) | 3,214 | 1,850 | merges map item 9 (C6/over-reliance now has its explicit 918-word source, not omitted); 4.8.9 moves to §4.10 |
| 4.9 Practical Implications for Palestinian Manufacturing | 5.3.1, 5.3.2, 5.3.4–5.3.6 (+ header 73) | 1,935 | 1,450 | Cp/Cpk figures (§5.3.4) kept in full; feasibility number cross-referenced to §4.1 |
| 4.10 Limitations and Threats to Validity | 5.4 (L1–L12), 5.5.1, 5.5.2, 5.5.3 (ProBayes), 5.5.4, 5.5.5 (+ header 4), 4.8.9 | 4,022 | 2,650 | consolidates map item 10; **ProBayes condensed to ~550 words per resolved Open Question 2, every number kept**; points to Appendix C §C.8 per your instruction |
| 4.11 Summary | 4.9 + "Result in One Paragraph" + 5.6 | 1,022 | 400 | merges map item 12 |
| **Chapter 4 total** | | **27,472** | **17,190** | **~37% cut** |

Row sums checked by hand: Now column = 354+437+3445+2983+1725+5643+1982+710+3214+1935+4022+1022 = **27,472**. This is higher than the 26,964 baseline because the Ch.3-moved-in content (~510 words: ~350 into §4.5, ~160 into §4.6) is source text that already belongs to Ch.3's own 15,326-word total — it is not double-counted in the thesis as a whole, only shown here twice (once in Ch.3's table, once here) so both receiving and donating sections are traceable, per your instruction. Planned column = 100+240+1850+1900+1300+3650+1250+550+1850+1450+2650+400 = **17,190**.

This still lands at the top of the 15,000–17,000 range rather than the
middle, for the same reason as before: the melt/mold channel finding
(§4.3), the circularity mechanism and the ablation/McNemar comparison
(§4.5), and the defensible-protocol taxonomy and recipes-as-hypotheses
(also §4.5) are all held near full strength. If ~17,190 needs to come down,
the next cuts in order of willingness are §4.8's free-text synthesis, §4.9's
recommendations subsection, and §4.2's confusion-matrix/ROC merge — none of
which touch a protected finding.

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
| C | Expert Evaluation Questionnaire Instrument | **keep fully unchanged, including §C.8**, per your instruction — fix cross-refs only. The merged §4.10 Limitations points to §C.8 rather than restating it; §C.8 itself is not touched. | B |
| D | Artefact Index | **merge** into new Appendix C, §C.1 | C.1 |
| E | Selected Code Listings | **merge** into new Appendix C, §C.2; **fix the 10-instance `\cite{refN}` → `[N]` bug** (section 1b) | C.2 |
| F | Application Screenshots | **keep unchanged**, fix cross-refs only | D |
| G | Declaration of AI Tool Use | **keep unchanged** + **add one dated line** noting the concise version was prepared, same disclosure standard as existing text | E |

---

## 4. Proposed new structure with word budgets

**Revised per your 2026-12-05 feedback.** The version of this table you
reviewed implied ~12,000 words for Ch.3 from its own stated per-section
actions — it didn't add up, because the actions were described qualitatively
("condense ~40%") without being checked against an actual per-subsection
count. The two detailed tables above (§3, Ch.3 and Ch.4) now carry a
"Now"/"Planned" column for every subsection, measured with
`texcount -sub=subsection`, and are the numbers that roll up into this table.

| Chapter | Target words (body text) | Current combined words | Planned | Cut |
|---|---:|---:|---:|---:|
| 1. Introduction | ≤3,500 | 3,470 | ~3,470 | none (already inside budget) |
| 2. Literature Review | no forced ceiling — dataset-bullet trim only | 10,733 | ~10,400 | ~3% |
| 3. Methodology | 8,000–9,000 | 15,326 | ~8,890 | ~42% |
| 4. Results and Discussion | 15,000–17,000 | 26,964 (old Ch.4+5) | ~17,190 | ~36% |
| 5. Conclusion and Future Work | ≤3,000 | 4,318 | ~3,000 | ~30% |
| **Body total** | | **60,811** | **~42,950** | **~29%** |

This lands just above the brief's 38,000–42,000 band, mainly because Ch.2 is
no longer forced down to ≤10,000 (per your instruction) and Ch.4 sits at the
top of its range to protect the five full-strength sections named above. If
the ~42,950 body total needs to come down further, Ch.4's "next cuts" list
(end of its table) is where I'd go, not Ch.2 or the protected Ch.4 sections.

Appendices: A, B (old C, **fully unchanged including §C.8** per your
instruction), D (old F), E (old G) keep their word counts essentially
unchanged (cross-refs only, plus one dated line added to E/old-G). New
Appendix C (merged D+E) keeps nearly all of both (artefact index + code
listings serve different readers, overlap was minimal on inspection) —
estimated ~2,700 words against the combined old 2,894, i.e. a trim of under
10%, from removing a handful of duplicate file-purpose sentences between the
two, plus the 10-instance code-listing bug fix (no word-count effect).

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
| 8 code listings (E.1–E.8) | Appendix E | **keep, move into new Appendix C §C.2**, 10-instance `\cite{refN}`→`[N]` bug fixed | appendix merge |

---

## 6. Open questions — resolved 2026-12-05

All three decided; nothing further open before Ch.3 editing.

1. **Appendix B's three source-paper-only facts** — **decision: drop.**
   Fold one sentence into the benchmark comparison only if that comparison
   turns out to need it (checked during the §3.4.3 edit); not pre-written
   into the plan since it may not be needed at all.

2. **ProBayes probe length** — **decision: condense to ~500–600 words, every
   number kept.** Locked at 550 in the §4.10 budget above.

3. **The two `thesis_latex/` defects** — **decision: yes, fix both in
   `thesis_latex/` directly.** Done: commit `1ceb8a5` on `main`, tag
   `long-version-234p` left unmoved, recompiled clean (234 pages, 0 errors).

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

---

## 8. Template spacing and the second condensing pass (2026-12-05)

### 8.1 Line spacing

The PPU template requires 1.5 line spacing in the body, single-spaced
tables/captions/references. Added to `preamble.tex`: `setspace` with
`\onehalfspacing` applied globally, `etoolbox`'s `\AtBeginEnvironment` hooks
switching `longtable`, `tabular` and `thebibliography` back to
`\singlespacing`, and `\captionsetup{font={small,singlespacing},...}` for
captions. **Measured page count at this spacing, current state (Ch.3 and
Ch.4 condensed once, Ch.1/Ch.2/Ch.5 still at their original length): 235
pages.** This is 10 pages below the 245 you measured — likely a difference
in which commit was compiled or how many passes were run; noting the
discrepancy rather than asserting agreement. Page counts from here on are
reported at this spacing.

### 8.2 The integrity rule changes

Previous rule: certain sections (the circularity mechanism, the
ablation/McNemar comparison, the defensible-protocol taxonomy, recipes-as-
hypotheses, the melt/mold channel finding) were held at near-full word
count. **New rule, superseding that: every number, every claim, and every
limitation stays, at the same strength — prose may be shortened anywhere,
including in those sections.** This pass therefore cuts connective tissue,
repeated framing ("as established in", "stated in advance"), and
elaboration in previously-protected sections too, while keeping every
figure, table, number, p-value, and claim intact.

### 8.3 New body targets

| Chapter | Current (combined) | Target | Cut |
|---|---:|---:|---:|
| 1. Introduction | 3,470 | **~2,500** | ~28% |
| 2. Literature Review | 10,733 | **~6,500** | ~39% |
| 3. Methodology | 9,088 | **~7,500** | ~17% |
| 4. Results and Discussion | 19,231 | **~12,000** | ~38% |
| 5. Conclusion and Future Work | 4,318 | **~2,500** | ~42% |
| **Body total** | **46,840** | **~31,000** | **~34%** |

Current figures are freshly measured (`texcount -brief -1`) on this
session's tree, not carried over from the Phase-1 baseline. Page-count goal:
~185–190 pages at 1.5 spacing (from 235 now, 234 at the Phase-0 baseline).

### 8.4 Per-section budget, Chapter 1 (target ~2,500)

| Section | Now | Planned | Note |
|---|---:|---:|---|
| Background and Motivation | 448 | 320 | trim prose |
| The Injection Molding Quality Problem | 237 | 180 | trim prose |
| Problem Statement | 609 | 420 | both problems kept, tighter |
| Research Questions | 322 | 280 | all 5 RQs kept verbatim in substance, light trim only |
| Objectives and Scope | 904 | 560 | all objectives/corrections/scope kept, heaviest trim in ch.1 |
| Contributions | 639 | 480 | all 6 contributions kept, tighter wording |
| Thesis Organization | 308 | 250 | rewritten for 5-chapter structure regardless |
| Chapter header/intro | 2 | 10 | — |
| **Total** | **3,470** | **2,500** | row sum checked |

### 8.4b Chapter 1 checkpoint result (2026-12-05) — target not fully reached

| Section | Planned | Actual | Over | Note |
|---|---:|---:|---:|---|
| Background and Motivation | 320 | 343 | 23 | — |
| The Injection Molding Quality Problem | 180 | 214 | 34 | — |
| Problem Statement | 420 | 562 | 142 | — |
| Research Questions | 280 | 305 | 25 | all 5 RQs kept verbatim in substance, as planned |
| Objectives and Scope | 560 | 691 | 131 | — |
| Contributions | 480 | 502 | 22 | — |
| Thesis Organization | 250 | 273 | 23 | rewritten for the 5-chapter structure; all cross-refs fixed |
| Chapter header/intro | 10 | 2 | −8 | — |
| **Total** | **2,500** | **2,892** | **392** | 15.7% over; see `REVISION_NOTES.md` Phase 2d |

### 8.5 Per-section budget, Chapter 2 (target ~6,500)

Per your instruction: §2.7 and §2.8 condensed least; §2.2–§2.6 condensed
hardest; §2.1 (methodological, not a finding) condensed hard too.

| Section | Now | Planned | Cut | Note |
|---|---:|---:|---:|---|
| §2.1 Review Approach | 722 | 380 | 47% | rationale/protocol/structure tightened; structure updated for new chapter numbers regardless |
| §2.2 Injection Molding and Quality Challenges | 1,663 | 850 | 49% | every claim kept (defect modes, standards, Palestinian context), citation-dense prose cut |
| §2.3 ML for Quality Prediction | 1,580 | 820 | 48% | Polenta benchmark detail stays (Ch.3 depends on it), survey prose cut |
| §2.4 Explainable AI | 2,291 | 1,355 | 41% | largest section, most cross-referenced by Ch.3/Ch.4 (SHAP/LIME/counterfactual-desiderata definitions) — cut least of §2.2–§2.6 for that reason |
| §2.5 RCA in Smart Manufacturing | 1,349 | 700 | 48% | every gap/limitation claim kept |
| §2.6 Quality 4.0 | 801 | 420 | 48% | — |
| §2.7 Validation of Explanations | 1,456 | 1,230 | 16% | kept strongest — the pivotal section, light trim only |
| §2.8 Research Gap and Positioning | 867 | 735 | 15% | kept strongest — both positioning tables stay in full |
| Chapter header/intro | 3 | 10 | — | — |
| **Total** | **10,733** | **6,500** | **39%** | row sum checked |

### 8.6 Per-section budget, Chapter 3 (target ~7,500; second pass on an already-condensed chapter)

| Section | Now | Planned | Cut | Note |
|---|---:|---:|---:|---|
| Research Design | 626 | 480 | 23% | — |
| Dataset | 1,639 | 1,350 | 18% | all tables, all numbers kept |
| Preprocessing Pipeline | 360 | 300 | 17% | already a compact table |
| Model Selection | 1,006 | 820 | 18% | all 5 deviations kept |
| Explanation Layer | 723 | 580 | 20% | — |
| Counterfactual RCA Engine | 1,847 | 1,600 | 13% | **every algorithm parameter kept**; smallest proportional cut, core contribution |
| Quality 4.0 Supporting Modules | 390 | 320 | 18% | the 3 load-bearing caveats kept |
| Implementation | 792 | 650 | 18% | — |
| Evaluation Design | 1,515 | 1,250 | 17% | — |
| Summary | 184 | 130 | 29% | — |
| Chapter header | 5 | 20 | — | — |
| **Total** | **9,088** | **7,500** | **17%** | row sum checked |

### 8.6b Chapter 3 checkpoint result (2026-12-05) — target not fully reached

| Section | Planned | Actual | Over | Note |
|---|---:|---:|---:|---|
| Research Design | 480 | 604 | 124 | — |
| Dataset | 1,350 | 1,639 | 289 | all tables, all numbers kept; largely untouched this pass |
| Preprocessing Pipeline | 300 | 360 | 60 | already a compact table |
| Model Selection | 820 | 1,008 | 188 | all 5 deviations kept, incl. the restored 3.565/3.606 intermediate values |
| Explanation Layer | 580 | 692 | 112 | — |
| Counterfactual RCA Engine | 1,600 | 1,831 | 231 | every algorithm parameter kept |
| Quality 4.0 Supporting Modules | 320 | 374 | 54 | the 3 load-bearing caveats kept |
| Implementation | 650 | 789 | 139 | — |
| Evaluation Design | 1,250 | 1,506 | 256 | — |
| Summary | 130 | 184 | 54 | — |
| Chapter header | 20 | 5 | −15 | — |
| **Total** | **7,500** | **8,992** | **1,492** | 19.9% over; see `REVISION_NOTES.md` Phase 2d |

### 8.7 Per-section budget, Chapter 4 (target ~12,000; second pass, protection relaxed to prose-only)

| Section | Now | Planned | Cut | Note |
|---|---:|---:|---:|---|
| Experimental Setup | 408 | 280 | 31% | — |
| Classifier Performance | 2,148 | 1,250 | 42% | all tables/figures kept |
| Explanation Layer Results | 2,237 | 1,300 | 42% | melt/mold finding's evidence and conclusion kept in full, framing prose cut |
| Counterfactual RCA Results | 1,297 | 800 | 38% | worked example kept in full |
| Independent Validation and the Circularity Finding | 4,269 | 2,800 | 34% | smallest proportional cut — every number, every p-value, the defensible-protocol taxonomy and recipes-as-hypotheses all kept, only connective prose cut |
| Tier Cascade Sensitivity | 1,517 | 950 | 37% | both sweep tables kept in full |
| Drift Detection Validation | 557 | 350 | 37% | — |
| Expert Evaluation Sub-Study | 1,839 | 1,150 | 37% | all Likert/behavioural results kept, free-text sample trimmed further |
| Practical Implications | 1,484 | 850 | 43% | Cp/Cpk figures kept in full |
| Limitations and Threats to Validity | 2,624 | 1,850 | 30% | **L1–L12 and every threat kept**, ProBayes stays at ~550 (already minimal), smallest proportional cut alongside Independent Validation |
| Summary | 705 | 350 | 50% | RQ table kept, prose cut further |
| Chapter header/intro | 145 | 70 | — | signposting cut, chapter roadmap no longer needed given fewer sections |
| **Total** | **19,231** | **12,000** | **38%** | row sum checked |

### 8.7b Chapter 4 checkpoint result (2026-12-05) — target not fully reached

| Section | Planned | Actual | Over | Note |
|---|---:|---:|---:|---|
| Experimental Setup | 280 | 350 | 70 | — |
| Classifier Performance | 1,250 | 1,577 | 327 | — |
| Explanation Layer Results | 1,300 | 1,726 | 426 | largest remaining overage |
| Counterfactual RCA Results | 800 | 937 | 137 | — |
| Independent Validation and the Circularity Finding | 2,800 | 2,768 | −32 | left alone, already at budget |
| Tier Cascade Sensitivity | 950 | 1,082 | 132 | — |
| Drift Detection Validation | 350 | 429 | 79 | — |
| Expert Evaluation Sub-Study | 1,150 | 1,267 | 117 | — |
| Practical Implications | 850 | 842 | −8 | left alone, already at budget |
| Limitations and Threats to Validity | 1,850 | 1,737 | −113 | left alone, already under budget |
| Summary | 350 | 611 | 261 | — |
| Chapter header/intro | 70 | 63 | −7 | — |
| **Total** | **12,000** | **13,359** | **1,359** | 11.3% over; stopped here rather than pushed further at risk to numbers/hedges/cross-refs — see `REVISION_NOTES.md` Phase 2c |

### 8.8 Per-section budget, Chapter 5 / old Chapter 6 (target ~2,500)

| Section | Now | Planned | Cut | Note |
|---|---:|---:|---:|---|
| Summary of the Research | 434 | 200 | 54% | the detailed version now lives in Ch.4 §4.11; this is a brief recap only |
| Answers to the Research Questions | 1,318 | 750 | 43% | all 5 RQ answers kept, RQ4 (the central finding) kept fullest |
| Contributions Revisited | 923 | 650 | 30% | all 8 contributions and their "not claimed" statements kept |
| Future Work | 1,201 | 700 | 42% | all F1–F10 items kept, stated more tersely |
| Concluding Remarks | 436 | 180 | 59% | the rhetorical closer, shortened under the relaxed rule |
| Chapter header | 5 | 20 | — | — |
| **Total** | **4,318** | **2,500** | **42%** | row sum checked |

### 8.8b Chapter 5 checkpoint result (2026-12-05) — target not fully reached

| Section | Planned | Actual | Over | Note |
|---|---:|---:|---:|---|
| Summary of the Research | 200 | 324 | 124 | — |
| Answers to the Research Questions | 750 | 1,143 | 393 | all 5 RQ answers kept, RQ4 kept fullest; largest remaining overage |
| Contributions Revisited | 650 | 801 | 151 | all 8 contributions and their "not claimed" statements kept |
| Future Work | 700 | 846 | 146 | all F1–F10 items kept |
| Concluding Remarks | 180 | 349 | 169 | — |
| Chapter header | 20 | 5 | −15 | — |
| **Total** | **2,500** | **3,468** | **968** | 38.7% over, the largest proportional overage of this pass; see `REVISION_NOTES.md` Phase 2d |

### 8.9 Not yet authorised

This section is the Phase-2b planning deliverable only. No chapter content
is edited under it.

### 8.10 Approved, with standing rules added (2026-12-05)

Checkpoint order for this pass, per instruction: **Ch.2 alone, then Ch.4
alone, then Ch.1, Ch.3 and Ch.5 together.** Each checkpoint reports words,
pages, cross-reference count, uncited-reference count, and the
dropped-number list.

Three standing rules added, in force from here on:

1. **Dropped-number check at every checkpoint**, via `check_dropped_numbers.sh`
   (added this session): every decimal/percentage/count/p-value present in
   `thesis_latex/`'s chapters and absent from `thesis_concise/`'s chapters
   and appendices is listed and triaged by hand as "restored" or
   "intentionally removed (reason)" — a result value is never marked
   intentionally removed. Run once already, against the first-pass state
   (Ch.3, Ch.4): 27 candidates found, 17 genuine drops restored (full
   remediation log in `REVISION_NOTES.md`), 10 confirmed as rounded
   restatements of values that remain exactly elsewhere.
2. **Citations move with their sentence.** When a sentence is cut, its
   citation(s) must land in a remaining sentence if that citation would
   otherwise go uncited. `check_uncited_refs.sh` must read 0 at every
   checkpoint — it already does (0 of 99).
3. **Citation reordering is a Phase-3 task, not done per-checkpoint.** Because
   citations here are typed numerals, cutting a reference's first mention
   can break IEEE first-appearance order within the body even while the
   uncited check stays at 0. Phase 3 will write a script to renumber the
   typed citations and reorder `references.tex` by first appearance in the
   final text, verifying every `\bibitem` is cited in order. Not written yet.

Not yet started: Ch.2's edit, the first checkpoint of this pass.

---

## 9. Final checkpoint and Phase 3 (2026-12-05)

**Second-pass body total, projected vs. actual:**

| Chapter | Target | Actual | Over |
|---|---:|---:|---:|
| 1. Introduction | 2,500 | 2,892 | 392 (15.7%) |
| 2. Literature Review | 6,500 | 6,676 | 176 (2.7%) |
| 3. Methodology | 7,500 | 8,992 | 1,492 (19.9%) |
| 4. Results and Discussion | 12,000 | 13,359 | 1,359 (11.3%) |
| 5. Conclusion and Future Work | 2,500 | 3,468 | 968 (38.7%) |
| **Body total** | **31,000** | **35,387** | **4,387 (14.2%)** |

Every chapter landed over its target; none was pushed further once the
remaining cuts started trading off against a number, a hedge, a
cross-reference, or a citation (the integrity rule's floor, not a word-count
floor). **Page count: projected ~185–190 pages at 1.5 spacing; actual 209
pages.** The gap is consistent with the word-count gap above — not a
separate formatting regression — and the appendix restructure (§C below)
and Phase 3 cleanup did not add pages net (the deleted Appendix B and the
~10% trim from merging D+E roughly offset the two new sections of prose this
checkpoint added to Appendix A/G).

**Appendix restructure, executed exactly as the table in §3 above specified:**
Appendix B deleted (content already fully absorbed into ch3.tex §3.4.3, confirmed
orphaned — its own label `hyperparameter-provenance-appendix` was referenced
nowhere else in the document before deletion). Appendices D (Artefact Index)
and E (Selected Code Listings) merged into one chapter — kept at the old D's
label `artefact-index` since that label was already cross-referenced from
ch4.tex — with D's and E's own sections demoted to subsections under new
top-level §C.1/§C.2 headers. The 10-line `\cite{refN}` bug in the merged-in
code listings (Python array indexing `[0]`, `[1]`, `[2]` inside
`\begin{verbatim}` blocks, corrupted to `\cite{ref0}` etc. by some earlier
process, which would have rendered as literal `\cite{ref0}` text since
`\cite` is not interpreted inside `verbatim`) is fixed. Appendices A, C
(old), F, G keep their content unchanged apart from cross-reference repair;
G gained the one dated line about this concise version's own preparation.
Re-lettering (A unchanged, old C → B, merged D+E → C, old F → D, old G → E)
is automatic from `\input` order in `main.tex` — no `\label` strings needed
renaming — except for 8 manually-typed "Figure F.N" captions in the old
Appendix F (now D), which had no `\ref` mechanism to update automatically and
were hand-relabelled "Figure D.N".

**Cross-reference repair.** Ch.1 and Ch.5 turned out to still carry the
hardcoded old-numbering cross-references from before the Ch.4+5 merge
(`§5.1.3`, `§6.4`, `Chapter 1, 3, 4, 5 and 6`, etc.) — apparently never
converted when that merge happened. All appendices except the already-clean
A had similar hardcoded references, mostly to the pre-merge Ch.4/Ch.5/Ch.6
numbering (95 hardcoded references total across the 7 original appendix
files). All mapped to their current `\ref` labels by content/theme, not by
position, since the chapter merge changed which old section landed where.
`check_crossrefs.sh` (whole body) now reports 0.

**Phase 3a — citation renumbering (script written and run).** A one-off
PowerShell script scanned the body in reading order (ch1–ch5, then
Appendix A, C, D, F, G) for every `{[}N{]}` occurrence, recorded first-appearance
order, reordered `references.tex`'s `\bibitem` blocks to match (the
`\bibitem{refN}` key strings were left unchanged — nothing in this document
cites via `\cite{}`, so the keys are not rendered or otherwise meaningful,
only the blocks' sequence is), and rewrote every in-text `{[}N{]}` to its new
number in one mapped pass. Verified: scanning the renumbered body again
yields the sequence 1, 2, 3, …, 99 exactly, with no gaps or repeats, and
`check_uncited_refs.sh` still reads 0 of 99. The one descriptive citation-range
in ch5.tex ("the consolidated reference list [1]–[99]") was excluded from the
first-appearance scan since it names the list's span, not a citation of
reference 1 and reference 99 specifically.

**Phase 3b — overfull-hbox cleanup.** `\usepackage{xurl}` added to
`preamble.tex` (after `hyperref`, before `cleveref`) so `\path{}`/`\url{}`
break at slashes, underscores, and dots instead of overflowing. The 62
instances of `\texttt{file/path/with_underscores}` across chapters and
appendices — the genuine file-path and URL references, matched by requiring
at least one `/` in the texttt content — converted to `\path{file/path/with_underscores}`
(unescaping the `\_` sequences `\path` doesn't need). One command-line flag
notation, `\texttt{-\/-split}`, was deliberately left as `\texttt{}` since it
is not a path. This fixed the two worst overfull boxes in the document (302pt
and 187pt, both long file paths in Appendix C's asset-index tables) and
reduced the total overfull-hbox count from 452 to 405. The remainder are
either inside `\begin{verbatim}` code listings (expected for reproduced
source code — long lines in real code are not a defect, and `\path{}` does
not apply inside `verbatim`) or single-word code identifiers with no slash,
underscore-run, or other break point for `\path{}`/`xurl` to use, concentrated
in narrow table columns; both categories are outside the "xurl/`\path{}`"
remedy this plan specified and were left as a lower-priority, separate
formatting issue.

**Final build:** 3 consecutive clean xelatex passes, 0 errors, 0
undefined/multiply-defined references, 209 pages. `check_crossrefs.sh`,
`check_uncited_refs.sh`, and `check_dropped_numbers.sh` all pass (0, 0/99,
and 7 already-triaged non-drops respectively — see `REVISION_NOTES.md` Phase
2d for the two new dropped-number candidates this checkpoint found and
restored, `3.565`/`3.606`, the unrounded intermediate values in ch3.tex's
features-per-split equivalence discussion).

**Correction (2026-12-05, Phase 3c):** the "0 undefined references" above
was wrong. That build reused stale `.aux` content in which the label
`what-the-shap-attributions-say-about-the-process` still existed; a build
from a fully wiped state printed "??" at ch3.tex:297, ch4.tex:752 and
ch4.tex:1583. Fixed in Phase 3c (below) by pointing all three at
`global-shap-feature-importance`. Every build since uses `build_clean.sh`
(delete all .aux/.toc/.lof/.lot/.out, three passes, grep for "undefined").

### 8.6c Chapter 3 third pass (2026-12-05, Phase 3c) — target reached

Applied the §8.6 budget to the chapter as it stood after §8.6b, with every
algorithm parameter kept. Measured with `texcount -sub=section`
(text+headers+captions):

| Section | Planned (§8.6) | After §8.6b | Now | vs plan |
|---|---:|---:|---:|---:|
| Research Design | 480 | 604 | 502 | +22 |
| Dataset | 1,350 | 1,639 | 1,340 | −10 |
| Preprocessing Pipeline | 300 | 360 | 291 | −9 |
| Model Selection | 820 | 1,008 | 886 | +66 |
| Explanation Layer | 580 | 692 | 538 | −42 |
| Counterfactual RCA Engine | 1,600 | 1,831 | 1,473 | −127 |
| Quality 4.0 Supporting Modules | 320 | 374 | 342 | +22 |
| Implementation | 650 | 789 | 681 | +31 |
| Evaluation Design | 1,250 | 1,506 | 1,270 | +20 |
| Summary | 130 | 184 | 155 | +25 |
| Chapter header | 20 | 5 | 5 | −15 |
| **Total** | **7,500** | **8,992** | **7,484** | **−16** |

(The section rows sum to 7,483; the whole-file `texcount -brief -1` total is
7,484. The one-word difference is texcount's section split, not an edit.)

How the cut was made: connective prose and repeated framing removed in every
section; the Evaluation Design paragraph "What this establishes and what it
does not", a near-verbatim repeat of the verifier subsection's closing
paragraph, reduced to one sentence pointing there (claim strength kept:
"substantial strengthening over self-report, substantial weakening relative
to physical trial"); the architecture paragraph, which restated its own
figure caption, reduced to the layering plus the one point the argument needs
(the verifier judges every counterfactual before any output); the
architecture caption tightened (−32 words). Integrity checked by diffing the
chapter against the committed version: **no number, citation or
cross-reference was lost** (the only label change is the deliberate
SHAP-label repoint above).

## 10. Phase 3c — PPU template, Ch.3 third pass, overfull boxes (2026-12-05)

Final state: **189 pages** from a clean build (172 at the long version's
own single-spaced layout, for a like-for-like comparison with its 234).
Body 33,891 words against the 60,811 baseline (−44%). 0 errors, 0 undefined
references, 0 overfull boxes wider than 10 pt. Details in `REVISION_NOTES.md`
Phase 3c; supervisor-facing summary in `SUPERVISOR_RESPONSE.md`.
