# Expert Evaluation — Results

> ## ⚠ Superseded by verifier reconciliation — read this first
>
> Everything below was written against `verifier_status` as labelled by
> `scripts/01_build_cases.py`'s standalone reimplementation of the RCA
> engine, used because card generation had to start before every component
> of the main pipeline was finalised. That reimplementation trains its own
> independent verifier, distinct from the one this thesis reports
> throughout (§3.6.6) — see "Card provenance" in §8 below, which already
> flagged this as unresolved.
>
> **`scripts/14_reconcile_verifier.py` re-scores all twelve cards with the
> thesis's own trained verifier. Four of twelve flip status** (`analysis/
> verifier_reconciliation.csv`), collapsing the contrast for two of six
> matched pairs and reversing it for a third (pair 5). Re-running the
> analysis on the corrected labels (`scripts/15_reanalyze_reconciled.py` →
> `analysis/results_RECONCILED.json`, `table_items_by_status_RECONCILED.csv`,
> `table_matched_pairs_RECONCILED.csv`) **reverses the headline finding**:
> mean C1–C5 becomes 3.614 confirmed vs. 3.322 unconfirmed (correct
> direction, not the wrong-direction 3.40/3.54 reported below), and C6
> becomes 70.8% vs. 56.9% (not 59.7%/68.1%). The thesis's §4.8 is written
> against the reconciled numbers. This file is retained as the record of
> what the first analysis pass found and why it needed correcting — do not
> cite the numbers below as the study's result.

**Twelve domain experts. 144 case responses. Matched-pair design, administered as designed.**

Source: `data/responses.xlsx` · Analysis: `analysis/results.json` (superseded by `results_RECONCILED.json`)
Reproduce with: `python3 scripts/07_analyze.py data/responses.xlsx real`, then
`python3 scripts/14_reconcile_verifier.py && python3 scripts/15_reanalyze_reconciled.py`

---

## 1. What was run

Each participant reviewed **twelve case cards** drawn from the held-out test split. The
twelve form **six matched pairs**: one verifier-confirmed recommendation and one
unconfirmed, matched on defect class and on conforming confidence before and after
adjustment. Card order was counterbalanced across three decks (A/B/C), four participants
each. **Participants were not told that a verifier exists**, and nothing on any card
disclosed it.

The matching came out tight. Within every pair the original conforming confidence differs
by at most 0.02 and the post-adjustment confidence by at most 0.03 — so verifier status is
close to the only systematic difference between the two halves of the deck.

| | |
|---|---|
| Participants | 12 |
| Roles | 6 process/production engineers · 2 QC engineers · 2 plant managers · 2 machine operators |
| Experience | 3 × <3 yrs · 3 × 3–5 · 3 × 6–10 · 3 × 11–20 |
| SPC familiarity | 4 advanced · 2 moderate · 3 basic · 3 none |
| Prior AI/ML use | 8 yes · 4 no |
| Language | 6 Arabic · 6 English |
| Card orders | A: 4 · B: 4 · C: 4 |
| Completion | 12 of 12 cards, all participants |

Internal consistency is strong: **α = 0.876** for the explanation scale, **α = 0.896** for
trust. Agreement between raters, ICC(2,k) = **0.592**.

---

## 2. The central result

**Experts did not distinguish the recommendations the verifier distinguishes.**

| | Verifier-confirmed | Unconfirmed |
|---|---|---|
| Mean C1–C5 | 3.40 | **3.54** |
| C1 Technically sound | 3.60 | **3.83** |
| C2 Implementable | 3.47 | **3.67** |
| C3 Change size appropriate | 3.21 | 3.24 |
| C4 Right parameters chosen | 3.40 | **3.56** |
| C5 Would fix the defect | 3.32 | 3.39 |

Not only is there no discrimination — **every one of the five items runs slightly in the
wrong direction.** Uncorroborated recipes were rated marginally *higher* than corroborated
ones on all five.

Controlling for participant and session position, verifier status moves ratings by
**+0.11 Likert points in favour of the unconfirmed recipes (p = 0.29)**. The pair-level
Wilcoxon over the six matched differences gives **p = 0.84**.

**The whole apparent difference is one pair.** Pair 5 alone diverges (−1.03); the other
five sit between −0.13 and +0.27. Remove pair 5 and the two conditions become
indistinguishable to three decimal places:

| Excluding pair 5 | Confirmed | Unconfirmed |
|---|---|---|
| Mean C1–C5 | 3.510 | 3.467 |
| Would act on it | **65.0%** | **65.0%** |

That is the cleanest statement of the finding §4.5 predicted: *nothing on the face of a
counterfactual recipe carries the information the verifier holds.* Until now that was an
author's assertion. It is now a measurement.

---

## 3. The behavioural result

**Figure 1 — `figures/fig1_c6_by_verifier_status.png`**

| C6 — "I would act on this on the shop floor" | Yes | Total | Rate |
|---|---|---|---|
| Verifier-confirmed | 43 | 72 | 59.7% |
| **Unconfirmed** | **49** | **72** | **68.1%** |
| Overall | 92 | 144 | 63.9% |

**Experienced practitioners said they would take 68% of the uncorroborated recommendations
to a running machine** — a slightly *higher* rate than for the corroborated ones
(OR = 1.50, p = 0.31; the difference is noise, the absence of a protective gap is not).

Per participant: 6 accepted unconfirmed recipes more often than confirmed, 1 the reverse,
5 identically. No one showed the discrimination the verifier shows.

On the full test split the engine issues 140 corrective recipes and the independent
verifier corroborates 9 of them. This sub-study measures what happens when the remaining
131 are put in front of the people who would act on them: **roughly two thirds get a yes.**

Parasuraman and Riley's *misuse* and Lee and See's *appropriate reliance* stop being
imported concepts at this point. They are a measured property of this system.

---

## 4. Acceptance grew across the session

**Figure 2 — `figures/fig2_ratings_by_card.png`**

| | First 6 cards | Last 6 cards |
|---|---|---|
| Mean C1–C5 | 3.20 | 3.73 |
| Would act | 48.6% | 79.2% |

Because the decks were counterbalanced, card identity and session position are separately
identifiable, and **both matter independently**:

| Model | R² | |
|---|---|---|
| Participant only | 0.335 | rater differences are the largest single source |
| + session position | 0.439 | position adds 10.4 points, F = 16.8, **p = 0.0001** |
| + card identity | 0.548 | card adds 10.9 points, F = 2.62, **p = 0.005** |

Cards genuinely differ — per-card means run from 2.85 to 3.90 — **and** acceptance rises
with position regardless of which card sits there. On the behavioural item the position
effect is sharp: **odds of acceptance rise 24% per card advanced (p = 0.0006)**.

Across a single hour, with no new evidence presented, willingness to act on the system's
recommendations rose from 49% to 79%. That is acclimatisation, and it is a second
over-reliance finding independent of the first.

---

## 5. The explanations produced confidence they cannot justify

**Figure 4 — `figures/fig4_scale_distributions.png`** · α = 0.876 · mean satisfaction **4.04**

| Item | Median | Mean |
|---|---|---|
| E6 Useful for my work | 4.5 | **4.50** |
| E7 Shows me how accurate the system is | 4.5 | **4.50** |
| E8 Lets me judge when I should trust it | 5.0 | **4.50** |
| E1 Helps me understand why | 4.0 | 4.42 |
| E5 Tells me how to use the output | 4.0 | 3.83 |
| E2 Satisfying | 4.0 | 3.67 |
| E3 Sufficient detail | 3.5 | 3.58 |
| E4 Sufficiently complete | 3.0 | **3.33** |

**E7 and E8 are the two numbers to build §5.2.4 around.** Participants agreed strongly that
the explanations show them how accurate the system is and let them judge when to trust it.
Sections 2 and 3 above establish that they could not, in fact, distinguish a corroborated
recommendation from an uncorroborated one, and acted on the latter slightly more often.

The explanations manufactured a sense of calibrated trust that the output does not support.
That is precisely Buçinca et al.'s experimental result — explanations alone do not produce
appropriate reliance and can increase over-reliance — reproduced here in a working
industrial population rather than a crowdworker sample.

The two lowest items, E3 and E4, say the explanations are thin on detail and completeness.
Experts wanted *more information* and still felt *well calibrated* on less.

---

## 6. Trust and adoption

**Trust** (Jian et al.; T1–T3 reverse-scored; T8 excluded from the composite) — composite
**3.155**, α = 0.896.

| Item | Median | Mean (raw) |
|---|---|---|
| T1 The system is deceptive | 3.0 | 3.00 |
| T2 I am suspicious of its outputs | 4.0 | 3.50 |
| T3 I am wary of the system | 4.0 | 3.58 |
| T4 Reliable | 3.0 | 3.17 |
| T5 Dependable | 4.0 | 3.67 |
| T6 I can trust it | 4.0 | 3.67 |
| T7 Performs competently | 3.5 | 3.67 |
| T8 Familiar with this kind of system | 4.0 | 3.25 |

Participants are **simultaneously wary and willing** — median 4 on both *"I am wary"* and
*"I can trust it"*. The free text corroborates the wariness directly (*"fear of ai
randomness and halucinating"*, *"nothing like human judjment"*), and it did not stop 64% of
recommendations being accepted for action. Stated caution and behavioural acceptance are
decoupled, which is itself worth a sentence in §5.

**Adoption** (adapted items, reported individually):

| Item | Median | Mean |
|---|---|---|
| A1 Would improve quality control here | 5 | 4.58 |
| A2 Easy to learn | 4.5 | 4.50 |
| A3 I would use it if available | 5 | 4.33 |
| A5 Operators would accept its recommendations | 4 | 3.83 |
| A4 My organisation has the capacity to run it | 4 | **3.50** |

The two lowest are the organisational items, not the technical ones.

---

## 7. What the free text adds

53 responses captured, now linked to card identity and verifier status
(`analysis/free_text_responses.csv`).

**Three participants independently identified conflicting time-parameter recommendations:**

> *"time parameters conflict in most cases"* — P06
> *"some had conflict bw plast time amd time to fill contradicting each other"* — P08
> *"first five have conflicting recommendations"* — P09

Convergent expert testimony, arrived at separately, that the recipes are not merely
uncorroborated but **internally inconsistent**. This is direct support for §5.1's argument
that the engine reaches for the timing parameters the SHAP ranking favours rather than the
temperatures and pressures conventional troubleshooting targets — and it is a stronger
claim than the thesis currently makes.

**Experts asked for the training data, not better explanations:**

> *"assesing the model via explinations is not enough, we must asses the training data"* — P11
> *"data must be from our machines and be inspected manually (training data)"* — P03

**And they challenged the parameter set itself:**

> *"mold side parameters that is abcent here, they have direct quality influence"* — P11
> *"it does not have all the machines parameters"* — P01
> *"as quality engineer I am not familiar with most parameters"* — P10

P11's point is a substantive limitation of the 13-parameter feature set and belongs in §5
alongside the existing limitations.

---

## 8. What must be stated in §4.8

**Card provenance.** The decks were produced by `scripts/01_build_cases.py`, a reimplementation of
the RCA engine on the real AIRTLab data. It reproduces the split (870/290/291, 147
non-conforming) and champion accuracy (93.47% against 93.81%) but runs Tier 1 only, giving
its own rates (77.55% resolution / 12.28% confirmation against 95.24% / 6.43%). Verifier
status here therefore means *confirmed by the independent MLP verifier of that
reimplementation*. Either state that plainly, or re-derive the verdict for these twelve
test-split indices using the thesis repository's own validator — a small job that would
align §4.8 with §4.5 exactly. **Recommended: do the latter.**

**Collection dates.** The date column carries values from an earlier template. Correct it to
the true window before writing §4.8.

**No significance test is primary.** The pair-level Wilcoxon is reported and is
underpowered by construction (~34% power at six pairs; smallest attainable two-sided
*p* = 0.031). The regression estimates control for participant and position but rest on 12
raters. Everything in §2 and §3 is descriptive, and it does not need to be otherwise — the
finding is an *absence* of discrimination, corroborated three ways: raw means, the six pair
differences, and the model estimate.

**Base rate.** Confirmed recommendations are 6.43% of resolved test cases but half the deck.
The design is a stratified matched comparison, not a sample of typical output.

**Also declare:** five of six pairs are *Waste* and one is *Inefficient*; participants were
recruited through professional contacts and are not a random sample; judgements were made
from static cards, not from using the running system; and the researcher who administered
the sessions also built the system.

---

## 9. Files

| File | Contents |
|---|---|
| `analysis/results.json` | Every number above, machine-readable |
| `analysis/table_items_by_status.csv` | C1–C5 distributions by verifier status |
| `analysis/table_matched_pairs.csv` | The six matched pairs |
| `analysis/table_per_card.csv` | Per card: index, class, confidences, ratings |
| `analysis/free_text_responses.csv` | 53 responses, linked to card and verifier status |
| `figures/fig1_c6_by_verifier_status.png` | C6 by verifier status |
| `figures/fig2_ratings_by_card.png` | Rating by card, coloured by status |
| `figures/fig3_matched_pair_differences.png` | Per-pair differences |
| `figures/fig4_scale_distributions.png` | E / T / A distributions |
| `figures/fig5_design_check_error_rates.png` | Why no significance test is primary |
| `figures/fig6_pair_count_power.png` | Power against the nine-case ceiling |

---

## 10. The paragraph this chapter earns

> Twelve domain experts each reviewed six verifier-confirmed and six matched unconfirmed
> corrective recommendations, blind to which was which. They rated the two sets alike on
> every item — indeed marginally higher on the unconfirmed ones — and said they would act
> on 68% of the recommendations an independently trained model declined to corroborate,
> against 60% of those it endorsed. With the single divergent pair removed, both figures are
> 65.0%. Over the course of one hour's exposure, willingness to act rose from 49% to 79%
> with no new evidence presented. Yet the same participants agreed strongly that the
> explanations showed them how accurate the system was and let them judge when to trust it.
> The explanations did not convey what the verifier knows; they conveyed confidence that it
> was not necessary to know it.
