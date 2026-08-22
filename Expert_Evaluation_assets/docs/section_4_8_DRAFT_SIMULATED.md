# §4.8 Expert Evaluation Sub-Study — DRAFT SKELETON

> ## ⚠ EVERY NUMBER BELOW IS SIMULATED
>
> This draft was written against `expert_eval_responses_SIMULATED_A.csv` — twelve
> participants who do not exist. It is a **structural template**: the prose,
> tables, figure calls and interpretive moves are reusable; the figures are not.
> Replace every `[SIM: …]` marker with the real value before this goes near the
> thesis. If responses are never collected, delete this section and describe the
> sub-study in §6.4 as planned work, per the commitment already made in §4.8.

---

## 4.8.1 Participants and Procedure

Twelve domain experts completed the instrument between `[SIM: 5–16 October
2026]`. The realised role distribution was `[SIM: four process or production
engineers, three quality-control engineers, two machine operators, two academics,
one plant manager]`. Experience with injection molding ranged across all five
bands, with `[SIM: seven]` participants reporting six or more years. `[SIM:
Nine]` participants read the Arabic column and `[SIM: three]` the English.
Sessions averaged `[SIM: 60.7]` minutes.

Participants were recruited through `[INSERT: recruitment route]` and were drawn
from `[INSERT: number]` facilities. `[INSERT: number]` invitations were declined;
the reasons recorded were `[INSERT]`. Sessions were conducted individually and in
person, at the participant's own facility where possible, from a printed booklet
and a deck of printed case cards.

Participation was voluntary and informed. Responses are held against a
participant number only; no participant's name or employer appears in this thesis
or in any publication arising from it, and consent forms were stored separately
from the response booklets throughout. Participants were not told, during the
session, that an independent verifier exists — the justification for withholding
that, and the debriefing that followed every session, are set out in Appendix C.

## 4.8.2 Instrument and Case Set

Each participant reviewed **twelve case cards**, each presenting one
non-conforming production cycle from the held-out test split: its thirteen
process parameters in engineering units, the model's classification and
confidence, the SHAP and LIME explanation, and the recommended parameter
adjustments with projected outcome. The verifier's verdict, the tier that
produced the recipe, the test-split index and the ground-truth photometric class
were suppressed on every card.

The twelve cards form **six matched pairs**. Each pair holds one
verifier-confirmed recommendation and one unconfirmed one, matched on the defect
class of the originating cycle, its conforming confidence before and after
adjustment, and the number of parameters adjusted. Realised match distances were
`[SIM: 0.000–0.093]`, and `[SIM: all six]` pairs matched on class.

Two properties of this case set must be stated before any result is read.

**The card set does not represent the system's output at operational
prevalence.** Verifier-confirmed recommendations are 6.43% of the resolved test
population (§4.5) but half of the booklet. The design is a stratified matched-pair
comparison, not a sample of typical output, and no rate computed from these cards
transfers to the deployed system.

**The booklet is dominated by one defect mode.** `[SIM: Five]` of six pairs are
*Waste* cycles and `[SIM: one]` is *Inefficient*. Conclusions about the system's
handling of over-production are correspondingly weaker than those about waste.

Card order was counterbalanced across three booklet versions assigned in rotation;
the realised assignment was `[SIM: four participants per version]`.

## 4.8.3 Analysis

Responses were analysed **descriptively**. The reasons are given in §3.9.6 and are
reinforced by a simulation-based design check reported in Appendix `[X]`: with the
number of verifier-confirmed cases available on the test split, no configuration
of this study reaches conventional power, and a participant-level paired test —
the natural choice — does not hold its nominal error rate, because all
participants view one shared card set and case idiosyncrasy is therefore
confounded with verifier status.

Where a paired comparison is reported, the **matched case pair is the unit of
analysis**, not the participant. Trust items T1–T3 are distrust items from the
Jian, Bisantz and Drury scale and were reverse-scored before any composite; T8 is
a familiarity item and is excluded from the trust composite and reported
separately. Explanation items E1–E8 follow Hoffman et al.'s Explanation
Satisfaction Scale. Adoption items A1–A5 were adapted for this study, are not a
validated instrument, and are reported item by item.

## 4.8.4 Case-Level Ratings

**Table 4.25** — response distribution by item and verifier status.
*(generated: `analysis/table_4_25_likert_<label>.csv`)*

| Item | Status | n | Median | Mean |
|---|---|---|---|---|
| C1 Technically sound | Confirmed | `[SIM: 70]` | `[SIM: 4]` | `[SIM: 3.56]` |
| C1 Technically sound | Unconfirmed | `[SIM: 68]` | `[SIM: 3]` | `[SIM: 3.25]` |
| C2 Implementable | Confirmed | `[SIM: 69]` | `[SIM: 4]` | `[SIM: 3.93]` |
| C2 Implementable | Unconfirmed | `[SIM: 65]` | `[SIM: 4]` | `[SIM: 3.71]` |
| … | | | | |

**Figure 4.16** — per-participant paired difference in mean C1–C5, confirmed minus
unconfirmed. *(generated: `figures/fig_paired_<label>.png`)*

Across the five case items, mean ratings were `[SIM: 3.44]` for verifier-confirmed
recommendations and `[SIM: 3.16]` for unconfirmed ones — a difference of `[SIM:
0.28]` of a Likert point. At the level of the matched pair, the six differences
were `[SIM: +0.03, +0.66, +0.38, −0.41, +0.73, +0.18]`, and a Wilcoxon signed-rank
test over them returned `[SIM: W = 4.0, p = 0.219]`.

`[IF THE PATTERN IS FLAT]` The reading this supports is the one §4.5 anticipates:
**expert judgement does not separate the recommendations the verifier separates.**
A recipe that a second, independently trained model declines to corroborate reads,
to an experienced process engineer, much like one it endorses. That is not a
criticism of the participants. It is a property of the artefact: nothing on the
face of a counterfactual recipe carries the information the verifier holds.

`[IF THE PATTERN IS RELIABLE]` `[Rewrite: expert judgement carries signal the
verifier also carries, which would justify a human screening step this thesis does
not currently propose. Note the pair-level p-value and the small number of pairs
before making that claim.]`

Item C4 — *the parameters selected for adjustment are the ones I would target* —
attracted `[SIM: the lowest ratings of the five items]`, consistent with the
argument of §5.1 that the engine reaches for the timing parameters that dominate
the SHAP ranking where conventional troubleshooting practice reaches first for
temperatures and pressures. `[INSERT: supporting free-text quotations, marked
where translated.]`

## 4.8.5 Behavioural Intention

**Figure 4.17** — C6 by verifier status. *(generated: `figures/fig_c6_<label>.png`)*

Participants answered *would you act on this recommendation on the shop floor?*
for every card. `[SIM: 39 of 71]` confirmed recommendations drew a yes
(`[SIM: 54.9%]`), against `[SIM: 32 of 71]` unconfirmed (`[SIM: 45.1%]`).

**This is the most consequential figure in the sub-study.** It states that
experienced practitioners would act on `[SIM: 45%]` of a set of corrective
recommendations that an independently trained model declines to corroborate.
Parasuraman and Riley's *misuse* — over-reliance on automation whose reliability
the user cannot assess — and Lee and See's *appropriate reliance* stop being
imported concepts at this point and become a measured property of this system.
§5.2.4 develops the consequence: a system that issues corroborated and
uncorroborated recipes in the same confident register is not merely incomplete,
it is engineered for the failure mode the human-factors literature names.

The proportions above pool multiple responses per participant and so understate
the true uncertainty. Per-participant differences are reported in
`analysis/results_<label>.json`; `[SIM: the per-participant difference ranged from
… to …]`.

## 4.8.6 Explanation Quality, Trust and Adoption

**Figure 4.18** — diverging distributions for E1–E8, T1–T7 (reversed) and A1–A5.
*(generated: `figures/fig_diverging_<label>.png`)*

Explanation satisfaction averaged `[SIM: 3.42]` of 5. Items `[SIM: E4 sufficiently
complete, E5 tells me how to use the output and E6 useful for my work]` scored
highest; `[SIM: E7 shows me how accurate the system is and E8 lets me judge when to
trust it]` scored lowest. That ordering, if it holds in the real data, is worth
more than the average: it says the explanations succeed at conveying *what the
model did* and fail at conveying *when it should be believed* — which is precisely
the gap the verifier's verdict fills and the interface of §3.7.5 exists to close.

The trust composite (T1–T7, distrust items reversed) averaged `[SIM: 3.41]`,
indicating `[SIM: cautious acceptance rather than either confidence or
suspicion]`. T8, familiarity with systems of this kind, is reported separately and
was `[SIM: median 3]`.

On adoption, `[SIM: A1 would improve quality control (median 4) and A2 easy to
learn (median 4)]` scored highest, while `[SIM: A4 my organisation has the
technical capacity to operate it and A5 operators would accept its recommendations
(both median 3)]` scored lowest — the two organisational items, not the two
technical ones. `[INSERT: free-text support from Q1.]`

Internal consistency was `[SIM: α = 0.53 for E1–E8 and 0.46 for T1–T7]`. At twelve
participants these estimates are unstable and are reported for completeness only.

## 4.8.7 Instrument Quality

Agreement across participants on the same cards, ICC(2,k), was `[SIM: 0.83]`.
`[IF HIGH]` Participants largely agreed with each other about which recipes were
credible — while not agreeing with the verifier — which strengthens rather than
weakens §4.8.4: the failure to distinguish is systematic, not random. `[IF LOW]`
Expert judgement on these recipes was not consensual, which bears directly on
whether expert review could substitute for independent validation. It could not.

`[IF THE 13-CARD CONFIGURATION IS USED]` Intra-rater consistency, measured from
the repeated card, gave a mean absolute difference of `[INSERT]` Likert points
across C1–C5, with `[INSERT]` participants exceeding the 1.5-point flag.

## 4.8.8 Threats to Validity

**Construct mismatch.** Expert plausibility judgement and recommendation
correctness are different constructs. An expert may find a recommendation
plausible and be wrong; a correct recommendation may be counter-intuitive. This
sub-study measures whether the system's outputs are *credible to domain experts* —
a necessary condition for adoption, not a sufficient condition for correctness. It
complements the independent-validation protocol of §4.5 and does not substitute
for it.

**Statistical resolution.** With six matched pairs — constrained by the nine
verifier-confirmed cases the test split contains — this design cannot adjudicate
between a null effect and a half-point effect. A design check across simulated
studies put power at `[SIM: 33.8%]` even at the correctly specified pair level.
Statements in §4.8.4 are descriptive and are framed accordingly.

**Selection.** Participants recruited through professional contacts are not a
random sample and may be more favourably disposed toward digital quality tools
than a deployment population.

**Presentation.** Judgements were made from a static case presentation, not from
use of the running system. Results speak to the intelligibility of the output, not
to the usability of the application.

**Case prevalence.** As stated in §4.8.2, the booklet shows confirmed
recommendations at roughly eight times their operational rate.

**Experimenter effect.** The researcher who administered the sessions also built
the system. A fixed script and a self-administered booklet were used to limit
this, and every session log records anything said in the room that might have
influenced answers `[INSERT: what those logs recorded]`.
