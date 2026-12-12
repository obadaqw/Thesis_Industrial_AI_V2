# Open questions from the Appendix C.2 fidelity check

The pseudocode in Appendix C.2 (Algorithms C.1–C.7) was read line by line
against `src/` and `scripts/` at commit 282c7ba. Every constant matches the
code, the old listings and Ch. 3 §3.6:

- 0.55, 0.02, 150, top-5, top-7, 15 neighbours, 2,000 LIME samples
- clip [−1, 1]
- MLP (100, 50), 1,000 iterations, early stopping with 20 iterations without improvement
- seeds 7 and 42

The two items below are places where the code, the old listing and Ch. 3 do
not say the same thing. Neither changes any reported number.

**Both resolved 2026-12-12.**
- **Q1: option (b).** One sentence was added to Ch. 3 §3.6.5. It says the clip
  acts on the whole scaled vector, and that this arose for validation cycle 75
  and test cycle 253, both times on a selected parameter, changing no
  reported result.
- **Q2: option (a).** Ch. 3 is unchanged; Table C.9 is sufficient.

The original write-up is kept below for the record.

## Q1. Tier 1 "freezes" the eight unselected features, but the clip acts on the whole vector

**Ch. 3 §3.6.2** says: "the other eight are frozen".

**Code** (`src/counterfactual_rca.py`, `_tier1`): only the five selected indices
receive a step. But `np.clip(x, -1.0, 1.0)` is applied to the whole vector after
each step. A held-out cycle can lie slightly outside [−1, 1], since the scaler
is fitted on training data (Ch. 3 §3.3 says so). If it does, an unselected
feature is clipped onto the bound on the first iteration. The acceptance test
and the verifier then judge the clipped vector. `_build_adjustments`, however,
reports only the selected features, so that change would not appear in the
recipe. Tier 2 behaves the same way. The ablation does not, because it reports
every feature that changed.

**Effect on reported results: none found.** Only two evaluated non-conforming
cycles lie outside the range by more than floating-point error:

| Split | Cycle | Out-of-range feature | Value |
|---|---|---|---|
| validation | 75 | Clamping force peak | 1.0235 |
| test | 253 | Closing force | −1.0651 |

Recomputing the TreeSHAP top 5 (read-only) shows that in both cases the
out-of-range feature is one of the five selected. The clipped change is
therefore part of the reported recipe. Both cycles resolved at Tier 1, and
Tier 2 does not activate at the default setting. Three more validation cycles
show `time_to_fill` = 1.0, which is float noise and below the 10⁻⁴ reporting
threshold.

**Options:**
- (a) Leave Ch. 3 as it is. The pseudocode already shows the clip on the whole vector.
- (b) Add one clause to Ch. 3 §3.6.5, e.g. "the clip applies to the whole vector,
  so an unselected parameter recorded marginally outside the training range is
  brought onto its bound; in the evaluated data this occurred only for
  parameters that were also selected".

## Q2. `TARGET_CLASSES` is not imported by `greedy_rca.py`

**Old Appendix C.2.1 listing text** said that `TARGET_CLASSES` "is imported by
evaluate_rca.py, compare_rca_methods.py, tier_sensitivity.py and greedy_rca.py,
so that one constant governs the entire system".

**Code:** `evaluate_rca.py`, `compare_rca_methods.py` and `tier_sensitivity.py`
import it from `counterfactual_rca.py`. `src/greedy_rca.py` instead defines its
own `TARGET_CLASSES = {1, 2}`. The value is identical, so no result is affected.

**Ch. 3 §3.2.3** also says that the ablation centroid uses the conformance
definition "as the constant `TARGET_CLASSES = {1, 2}` in
src/counterfactual_rca.py". That is true in value but not literally, since the
ablation reads its own copy.

**Done so far:** the false sentence went out with the old listing. The new
configuration table (Table C.9) states the actual situation: "src/greedy_rca.py
defines an identical copy".

**Options:**
- (a) Leave Ch. 3 §3.2.3 as it is. The value is identical.
- (b) Change Ch. 3 to "… as the constant `TARGET_CLASSES = {1, 2}` (defined in
  src/counterfactual_rca.py, with an identical copy in src/greedy_rca.py)".
- (c) Change the code so that `greedy_rca.py` imports the constant. This is
  outside this task's scope, because `src/` is not to be touched.

## Not a disagreement, noted for completeness

The old listings had been copied from an earlier version of the code.
- **Hard-coded class indices.** The listings showed `proba[1] + proba[2]` and
  `label=2`. The current code sums over `self.target_classes` and uses
  `self.target_class_label`, which defaults to 2. This generalisation was added
  for the external-validity probe and behaves identically at the defaults.
- **Proximity.** The harness computes proximity from the recipe's suggested
  values, rounded to 4 decimals in physical units and re-scaled, rather than
  from the raw counterfactual vector. Algorithm C.7 shows this. Ch. 3's
  definition ("L2 distance between original and counterfactual in scaled
  space") is consistent with it to within rounding.

---

# Earlier questions (all resolved)


**All three resolved 2026-12-05 — see `REVISION_PLAN.md` §6 for the locked
decisions.** Kept here for the record; nothing below is still open.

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

**Resolved: drop.** One sentence may be folded into the benchmark comparison
only if that comparison turns out to need it during editing.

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

**Resolved: condense to ~500–600 words, every number kept.**

## 3. Two pre-existing defects found in `thesis_latex/` while reading

- `appendices/appE.tex`: a pandoc-conversion artefact turned literal `[0]`,
  `[1]`, `[2]` Python array indices inside `verbatim` code blocks into
  `\cite{ref0}`, `\cite{ref1}`, `\cite{ref2}` — 10 instances (recounted; the
  first pass undercounted by two), renders as broken literal text in the
  compiled PDF (lines 62, 63, 70, 144, 175, 176, 177, 178, 227, 228).
- `chapters/ch3.tex` §3.2.2: says the correlation-heatmap figure is "shown
  as a heatmap in Chapter 4" and the descriptive-stats table is "tabulated
  in Appendix B"; both are actually only in Appendix A.

**Question:** do you want the same two one-line corrections applied to
`thesis_latex/` separately? That tree is otherwise out of scope for this
task and I have not touched it.

**Resolved: yes.** Fixed in `thesis_latex/` directly, commit `1ceb8a5` on
`main`, tag `long-version-234p` left unmoved. Recompiled clean (234 pages, 0
errors/undefined/multiply-defined). The identical defects in
`thesis_concise/` are fixed as part of the Appendix D+E merge and the Ch.3
edit pass (not yet done).
