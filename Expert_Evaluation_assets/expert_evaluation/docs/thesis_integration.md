# Where these findings go in the thesis

> **Superseded by verifier reconciliation.** The specific numbers quoted below (3.40 vs
> 3.54, 68.1% vs. 59.7%, etc.) are from the pre-reconciliation analysis and are now wrong
> in direction, not just in magnitude — see the notice at the top of `FINDINGS.md`. The
> thesis text (§3.9.6, §4.8, §5.2.3, §5.4, §6.4, Appendix C) has already been rewritten
> against the reconciled numbers (mean C1–C5 3.614 confirmed / 3.322 unconfirmed; C6 70.8%
> / 56.9%); this document's *structural* guidance below (what goes in which section, which
> quotes go where) remains valid and is what was followed.

A mapping from this package to the chapters, with the numbers each section needs and the
claims they will and will not support.

---

## §3.9.6 — Expert Evaluation Sub-Study (methodology)

Currently describes a two-case design. Replace with what was run:

- Twelve case cards per participant, forming **six matched pairs** — one verifier-confirmed
  recommendation and one unconfirmed, matched on defect class and on conforming confidence
  before and after adjustment.
- Verdict withheld; participants not told a verifier exists. Justification and debrief in
  Appendix C.
- Counterbalanced across three deck orders, four participants each.
- Constructs: C1–C5 per case, C6 behavioural, C7 free text; E1–E8 (Hoffman ESS), T1–T8
  (Jian, Bisantz & Drury), A1–A5 (adapted).

**Keep the "no significance testing" position and strengthen it.** It now rests on a
simulation-based design check, not only on sample size. One sentence does it:

> A simulation of the analysis plan conducted before collection established that a
> participant-level paired test does not hold its nominal error rate in this design — all
> participants view one shared card set, so case idiosyncrasy is confounded with verifier
> status, and the test returns a false positive in 47.5% of simulated studies with no true
> effect. The correctly specified pair-level alternative holds its error rate but reaches
> approximately 34% power at six pairs, which is the ceiling the nine available
> verifier-confirmed test cases permit. The sub-study is therefore descriptive by design.

Source: `analysis/design_check.json`, `analysis/pair_count_check.json`,
`docs/design_check_report.md`. Figures 5 and 6 support it if you want them in an appendix.

---

## §4.8 — Results

### 4.8.1 Participants and procedure
n = 12 · 6 process/production engineers, 2 QC engineers, 2 plant managers, 2 machine
operators · experience spread 3/3/3/3 across <3, 3–5, 6–10, 11–20 years · SPC familiarity
4 advanced, 2 moderate, 3 basic, 3 none · 8 with prior AI/ML exposure · 6 read Arabic, 6
English · decks A/B/C, four each · all completed all twelve cards.
**Insert the corrected collection dates and the recruitment route.**

### 4.8.2 Instrument and case set
Six matched pairs; within every pair the original conforming confidence differs by ≤0.02
and the post-adjustment confidence by ≤0.03. Full card table: `analysis/table_per_card.csv`.
Declare: confirmed recommendations are 6.43% of resolved test cases but half the deck; five
of six pairs are *Waste* and one *Inefficient*.

### 4.8.3 Analysis
Scoring rules — T1–T3 reverse-scored, T8 excluded from the composite, A1–A5 reported item
by item. Descriptive, for the reasons in §3.9.6.

### 4.8.4 Case ratings — **the central result**
Confirmed 3.40 vs unconfirmed 3.54; all five items run marginally in favour of the
unconfirmed recipes. Status effect controlling for participant and position: +0.11,
p = 0.29. Pair-level Wilcoxon p = 0.84. Pair 5 is the single divergent pair; excluding it,
3.510 vs 3.467.
→ Table from `analysis/table_items_by_status.csv`; Figure 3.

### 4.8.5 Behavioural intention — **the headline**
68.1% (49/72) would act on unconfirmed recommendations against 59.7% (43/72) on confirmed;
overall 63.9%. Excluding pair 5, both are 65.0%. Per participant: 6 higher on unconfirmed,
1 higher on confirmed, 5 equal.
→ Figure 1.

### 4.8.6 Session-position effect
48.6% → 79.2% across the twelve cards; odds of acceptance rise 24% per card advanced
(p = 0.0006). Card identity and position are separately identifiable thanks to
counterbalancing and both contribute (R² 0.335 → 0.439 → 0.548).
→ Figure 2.

### 4.8.7 Explanation, trust, adoption
Explanation satisfaction 4.04, α = 0.876 — E6, E7, E8 all 4.50; E4 lowest at 3.33. Trust
composite 3.155, α = 0.896. Adoption: A1 4.58, A2 4.50, A3 4.33, A5 3.83, A4 3.50.
→ Figure 4.

### 4.8.8 Threats to validity
Construct mismatch (credibility ≠ correctness) · statistical resolution · card provenance
(see below) · selection · static presentation, not use · base-rate over-representation ·
experimenter effect.

---

## §5.1 — Which parameters the engine reaches for

Three participants independently identified conflicting time-parameter recommendations:

> *"time parameters conflict in most cases"* — P06
> *"some had conflict bw plast time amd time to fill contradicting each other"* — P08
> *"first five have conflicting recommendations"* — P09

This is convergent expert testimony that the recipes are not only uncorroborated but
**internally inconsistent** — a stronger claim than the chapter currently makes, and worth
developing rather than quoting in passing.

C3 (*change size appropriate*) is the weakest item at 3.22 and C5 (*would fix the defect*)
at 3.35, against C1 (*technically sound*) at 3.72. Experts accept the direction and doubt
the magnitude.

---

## §5.2.4 — Over-reliance and appropriate reliance

This is where the sub-study pays off. Three findings compound:

1. Experts did not distinguish corroborated from uncorroborated recommendations.
2. They would act on 68% of the uncorroborated ones — no protective gap at all.
3. They agreed strongly (E7, E8 both 4.50) that the explanations show them how accurate the
   system is and let them judge when to trust it.

Together: the explanations produced a sense of calibrated trust that the output does not
support. That is Buçinca et al.'s result — explanations alone do not produce appropriate
reliance and can increase over-reliance — reproduced in a working industrial population
rather than a crowdworker sample, and it converts Parasuraman & Riley's *misuse* from a
cited concept into a measured property of this system.

The position effect is a second, independent over-reliance result: acceptance rose 30
percentage points across one hour with no new evidence presented.

Also worth a sentence: participants were **simultaneously wary and willing** — median 4 on
both *"I am wary of the system"* and *"I can trust it"*, with free text confirming the
wariness (*"fear of ai randomness and halucinating"*). Stated caution and behavioural
acceptance are decoupled.

---

## §5 limitations — new material from the experts

P11 challenged the feature set itself: *"mold side parameters that is abcent here, they have
direct quality influence"*, echoed by P01 (*"it does not have all the machines parameters"*).
A substantive limitation of the 13-parameter dataset, raised by practitioners rather than
inferred.

P11 and P03 both asked for the **training data**, not better explanations:
*"assesing the model via explinations is not enough, we must asses the training data"*.

---

## §6.4 — Future work

The design check bounds what a successor study can do: only nine verifier-confirmed cases
exist on the test split, so nine matched pairs (an 18-card, ~79-minute session) is the hard
ceiling, and even there power reaches 74.8% for a half-point effect. A properly powered
version needs a larger confirmed pool, which means either a larger test split or an
acceptance threshold that yields more confirmations. Say so explicitly — it tells the next
researcher what to change.

---

## Appendix C — Instrument

Reproduce the booklet in full, plus:

- the **card decks** (`materials/case_cards_deck_A/B/C.pdf`) — these are the stimuli and
  belong in the record;
- **scale provenance**: E1–E8 from Hoffman et al.'s Explanation Satisfaction Scale; T1–T8 a
  subset of Jian, Bisantz & Drury, with T1–T3 reverse-scored and T8 excluded from the
  composite; A1–A5 adapted for this study and not validated;
- the **withholding justification** and the debrief actually delivered
  (`materials/debrief_sheet.pdf`).

## Appendix G — AI assistance

Record that the card generator, the transcription workbook and the analysis pipeline were
produced with AI assistance, and that the design check was run before collection. Scripts
are in `scripts/`.

---

## Two corrections to make first

**Card provenance.** The decks came from `scripts/01_build_cases.py`, a reimplementation
that reproduces the split and champion accuracy but runs Tier 1 only, with its own rates
(77.55% / 12.28% against 95.24% / 6.43%). So "verifier-confirmed" here means confirmed by
*that* reimplementation's MLP verifier. Either state it plainly in §4.8.2, or re-derive the
verdicts for the twelve test-split indices in `analysis/table_per_card.csv` using the thesis
repository's own validator. **The second is better and is an afternoon's work** — it makes
§4.8 and §4.5 speak about the same verifier.

**Collection dates.** `data/responses.xlsx` carries template dates. Correct them. No result
depends on it, but the chapter states them.
