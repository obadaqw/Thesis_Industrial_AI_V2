# Expert Evaluation Sub-Study — Full Run Protocol

**Study.** Evaluating the intelligibility and credibility of an XAI-based quality-control and root-cause-analysis system for injection molding
**Researcher.** Eng. Obadah AlQawasema — Intelligent Systems Master Program, Palestine Polytechnic University
**Instrument.** `Expert_Evaluation_Questionnaire_1.docx` (bilingual EN/AR booklet, 12 cases, Parts 1–6)
**Status.** Administration protocol for the sub-study specified in thesis §3.9.6 and reported in §4.8; supersedes the two-case design currently in Appendix C.
**Version.** Draft 2 — 22 August 2026 — revised after an end-to-end dry run

---

> ### What changed in Draft 2, and why
>
> The study was executed end to end without participants (`docs/SIMULATION_REPORT.md`).
> Three provisions of Draft 1 did not survive it:
>
> | Draft 1 said | Draft 2 says | Because |
> |---|---|---|
> | 5 matched pairs + 2 repeat probes | **6 matched pairs**, optional 13th repeat card | At 5 pairs the smallest attainable two-sided Wilcoxon *p* is 0.0625 — significance is arithmetically impossible |
> | One exploratory Wilcoxon on per-participant differences (§6.4) | **Withdrawn.** Pair-level only, or none | It returns a false positive in 47.5% of simulated studies with a true effect of zero |
> | Flag raters with mean \|Δ\| > 1.0 | Threshold **1.5** | A perfectly consistent rater averages 0.687 |
>
> The second correction overturns a recommendation made in Draft 1. The thesis's
> original §3.9.6 position — no significance testing — was right, and now has a
> design check behind it rather than only a sample-size argument.

## 0. Before anything else: three decisions this protocol assumes

The uploaded booklet has grown well past what the thesis currently describes. Three things must be settled before a single expert is contacted, because they change the design, not just the wording.

| # | Issue | What this protocol assumes |
|---|---|---|
| 1 | Appendix C describes **2 cases, 20–25 min, items C1–C4 + O1–O5**. The booklet is **12 cases, 45–60 min, C1–C7 + E1–E8 + T1–T8 + A1–A5**. | The booklet is authoritative. §3.9.6, §4.8 and Appendix C are rewritten to match it (see §9). |
| 2 | The thesis states flatly that **no significance testing is performed**. Draft 1 assumed a 12-case within-participant design could support a paired comparison. | **It cannot** — see §6.4. Analysis is descriptive. The thesis's §3.9.6 position stands unchanged, now with a design check behind it. |
| 3 | Only **9 verifier-confirmed cases exist on the test split** (9 of 140 resolved, 6.43%). | The 12 cards are a **stratified, matched-pair sample**, deliberately not at operational base rate. This over-representation must be declared in §4.8 and never described as a sample of typical system output. |

---

## 1. Purpose and the question the design actually tests

The quantitative chapters establish that the RCA engine resolves 95.24% of non-conforming test cycles and that an independent verifier confirms 6.43% of those resolutions — an 88.81-point gap — and that *nothing on the face of a recipe distinguishes a confirmed one from an unconfirmed one*.

That last clause is a claim about human readers, and until now it has been asserted rather than measured. This sub-study measures it.

**Primary question.** Do domain experts, blind to the verifier's verdict, rate verifier-confirmed recommendations differently from unconfirmed ones?

**Both outcomes are results, and both are worth collecting.**

- **No difference** (the outcome the thesis predicts) is the stronger finding. It converts "indistinguishable on their face" from an author's assertion into an empirical observation, and it is direct evidence for the over-reliance argument of §5.2.4 — experts cannot filter what the verifier filters, so the interface must surface the verdict.
- **A reliable difference** is a more interesting finding still: it would mean expert judgement carries diagnostic signal the verifier also carries, and would justify a human-in-the-loop screening step the thesis does not currently propose.

**Secondary questions.**
1. Explanation satisfaction (E1–E8) across the twelve cases considered together.
2. Trust in the system as an automation artefact (T1–T8).
3. Perceived adoption feasibility in a Palestinian plastics facility (A1–A5).
4. The behavioural item C6 — *would you act on this on the shop floor?* — read against the verifier verdict. **This is the single most consequential number the study can produce.** If experts say "yes, I would act" at the same rate on unconfirmed as on confirmed recipes, the misuse risk of Parasuraman & Riley and the appropriate-reliance argument of Lee & See stop being literature citations and become a measured property of this system.

---

## 2. Participants

### 2.1 Target and minimum

| | Target | Acceptable floor |
|---|---|---|
| Participants | 10–12 | 6 |
| Sessions per participant | 1 | 1 |

Below 6 the sub-study should be reported as a **pilot of the instrument** rather than as a study of the system, and §4.8 reworded accordingly. Do not pad the number by admitting participants who fail the eligibility screen.

### 2.2 Eligibility

**Include** anyone who meets *both*:
- ≥ 3 years of hands-on involvement with injection molding — setting, running, troubleshooting, or supervising the process — **or** an academic/research role with published or taught work in polymer processing;
- ability to read either the English or the Arabic column of the booklet unaided.

**Exclude**
- anyone who has seen the system's interface, the thesis chapters, or a demo of the platform before their session;
- anyone the researcher supervises or grades;
- anyone who took part in the pilot (§3.4).

### 2.3 Composition target

Aim for spread, not balance — the population is small and forcing quotas will cost you participants.

| Stratum | Target n | Why it matters |
|---|---|---|
| Process / production engineers | 3–4 | The intended primary user of the recommendations |
| Quality control engineers / managers | 2–3 | The audience for the ISO 9001 reporting layer |
| Machine operators / setters | 2–3 | The people who would physically make the adjustment; C2 and A5 depend on them |
| Plant / production managers | 1–2 | Adoption and organisational-capacity items (A4) |
| Academics / researchers in polymer processing | 1–2 | Calibration against textbook practice rather than plant habit |

Record the realised distribution exactly; do not report a target as though it were achieved.

### 2.4 Recruitment route

1. Draw the frame from the **Palestinian Federation of Industries / plastics-sector membership lists** and PPU's industrial-liaison contacts. Build a written list of candidate facilities before contacting anyone, so the recruitment route is auditable.
2. Approach the **plant or QC manager first** with a one-page study summary (Arabic), requesting permission to invite one to three staff. Going through the employer first is both the practical route and the ethically clean one — but see §7.3 on coercion.
3. Follow up by phone. Offer to run the session at the participant's own facility, at a time of their choosing, outside a production changeover.
4. Recruit academics separately through PPU and the College of Engineering.
5. Keep a **recruitment log**: date contacted, route, outcome, reason for declining. Non-participation reasons belong in §4.8 as a selection-bias note.

**State plainly in §4.8:** participants recruited through professional contacts are not a random sample and may be more favourably disposed toward digital quality tools than a deployment population would be.

---

## 3. Materials

### 3.1 Master materials list (per session)

| Item | Qty | Notes |
|---|---|---|
| Case Cards #1–#12 | 1 set | A4, single-sided, colour, laminated or card stock. One card per cycle. Card order fixed by booklet version. |
| Response booklet | 1 | Printed duplex, stapled top-left, participant number written on the cover **before** the session |
| Consent form | 2 | One for the participant to keep, one for the researcher — **stored separately from booklets** |
| Parameter reference sheet | 1 | The 13 parameters with unit and one-line description, EN/AR — permitted throughout, in view at all times |
| Pen (black) | 2 | No pencils; no erasing |
| Session log sheet | 1 | Researcher-completed (§5.6) |
| Debrief sheet | 1 | Handed over **after** the booklet is sealed (§5.5) |
| A5 envelope | 1 | Booklet sealed into it in front of the participant at the end |

### 3.2 Case Card specification

One card = one production cycle. Every card carries the same five blocks in the same order and the same visual weight. Nothing on a card may hint at the verifier's verdict — not a mark, not a colour, not a word, not the card's position in the deck.

```
┌──────────────────────────────────────────────────────────────┐
│  CASE CARD #7            بطاقة الحالة رقم ٧                   │
├──────────────────────────────────────────────────────────────┤
│  BLOCK 1 — MEASURED CYCLE      دورة الإنتاج المقاسة           │
│  All 13 process parameters, engineering units, 3 s.f.        │
│  Two columns: parameter (EN / AR) | measured value + unit    │
├──────────────────────────────────────────────────────────────┤
│  BLOCK 2 — SYSTEM CLASSIFICATION      تصنيف النظام            │
│  Class: Waste / Acceptable / Target / Inefficient            │
│  Confidence: xx.x%   |  Conforming confidence: xx.x%         │
│  (Ground-truth photometric label is NOT shown)               │
├──────────────────────────────────────────────────────────────┤
│  BLOCK 3 — WHY (explanation)          سبب التصنيف             │
│  Top-5 SHAP contributions, signed, as a horizontal bar       │
│  LIME local direction for the same five parameters           │
│  One plain-language sentence per parameter, EN + AR          │
├──────────────────────────────────────────────────────────────┤
│  BLOCK 4 — RECOMMENDED ADJUSTMENTS    التعديلات الموصى بها     │
│  Parameter | Current | Suggested | Δ | ↑/↓   (engineering    │
│  units, never scaled units)                                  │
├──────────────────────────────────────────────────────────────┤
│  BLOCK 5 — PROJECTED RESULT           النتيجة المتوقعة        │
│  Predicted class after adjustment + conforming confidence    │
│  NO verifier verdict. NO tier label. NO case provenance.     │
└──────────────────────────────────────────────────────────────┘
```

**Suppressed on every card, without exception:** the verifier's verdict; the words *confirmed* / *unconfirmed* / *validator* / *verifier*; the tier that produced the recipe; the test-split index; the ground-truth photometric class; nearest-neighbour distance; anything about how many cards are of which type.

**Generation.** Cards are generated by one script from `counterfactual_cases.json` and the test-split predictions, so that no card is hand-assembled and no transcription error can enter. Commit the generator and the twelve rendered PDFs to the repo — they are study materials and must be auditable.

### 3.3 Case selection — the analytic core

**Sampling frame.** The 140 resolved non-conforming cycles of the test split; 9 verifier-confirmed, 131 unconfirmed.

**Design: 6 matched pairs = 12 cards.** *(revised in Draft 2)*

| Slot type | n cards | Unique cycles |
|---|---|---|
| Verifier-**confirmed** | 6 | 6 (of the 9 available) |
| Verifier-**unconfirmed** | 6 | 6, matched 1:1 to the confirmed cases |
| **Total** | **12** | **12** |

**Why six and not five.** The pair-level comparison is the only correctly specified test this design admits (§6.4), and its smallest attainable two-sided *p* is 2/2ⁿ. At five pairs that floor is 0.0625 — the test can never reject, however large the effect. Six pairs brings the floor to 0.0312 and is the smallest configuration in which a valid test is possible at all. Spending two of twelve card slots on repeat probes, as Draft 1 did, cost a pair and put the study below that floor.

**Optional 13th card.** Add one repeat of a card already shown, placed at least four positions from its twin and outside the paired set. This recovers the intra-rater consistency probe without costing a pair, at roughly three extra minutes. **Recommended.**

**Matching rule.** For each of the 6 confirmed cases, select the unconfirmed case that minimises the distance on, in priority order:
1. same predicted class of the original cycle (*Waste* / *Inefficient*);
2. closest original conforming confidence (target within ±0.05);
3. closest post-adjustment conforming confidence (within ±0.05);
4. same number of adjusted parameters (sparsity), and overlapping adjusted-parameter sets where possible.

Matching is what makes the comparison a comparison. Without it, a difference in ratings could be a difference in defect severity rather than in verifier status. **Record the realised match quality in a table in §4.8** — matched pairs that could not be matched tightly are a limitation, not a secret.

**Which 6 of the 9 confirmed.** Choose the 6 that are *matchable* under the rule above and that between them span both non-conforming classes. Document the rejection reason for the 3 not used. Test index **39** (the worked case of Table 4.16) should be one of the six, so the booklet and the thesis worked example are connected.

**Class balance is a live risk.** The dry-run selection returned five *Waste* pairs and one *Inefficient*. If the real pool does the same, consider loosening the match on one pair to bring in a second *Inefficient* case — and if it stays at five-to-one, declare it in §4.8 as a limit on what the booklet can say about over-production.

**The repeat probe, if used.** Not told to the participant; if one notices and asks, confirm honestly and continue — noticing is not a failure. A participant whose C1–C5 ratings across the twin cards differ by a mean of more than **1.5** points is flagged (not excluded) in the results table. *Draft 1 set that threshold at 1.0; simulation put a perfectly consistent rater at a mean absolute difference of 0.687, so 1.0 flags a large share of ordinary raters.*

> **Why not more pairs?** Only 9 verifier-confirmed cases exist on the test split, so 9 pairs — an 18-card, ~79-minute session — is the hard ceiling, and even there power reaches only 74.8% for a half-point effect. Going beyond 6 buys real power (7 pairs → 57.5%, 8 → 69.3%) at the cost of session length. If the supervisor wants the strongest version this data permits and participants will sit for it, **7 pairs / 14 cards / ~67 minutes** is the best value on that curve.

### 3.4 Booklet versions and counterbalancing

Order effects over a 12-card session are real: fatigue rises, and an expert who has praised three recipes in a row is primed to praise the fourth.

Produce **three booklet versions** (A, B, C), each with a different card order drawn from a Latin square, subject to two constraints:
- no more than two confirmed or two unconfirmed cards consecutively;
- position 1 is confirmed in version A, unconfirmed in version B, and alternates in C.

Assign versions in rotation by arrival order (P01→A, P02→B, P03→C, P04→A …). The version is printed on the booklet cover and recorded in the response template. With n≈10 this does not *balance* order — it *documents* it, which is the honest claim.

### 3.5 Language

The booklet is already bilingual, which is the right call — participants read whichever column they prefer without a version split.

- Have the Arabic column reviewed by **a second Arabic-speaking process or industrial engineer**, not a translator, focusing on terminology: مدة الحقن، زمن التلدين، قوة الغلق، الضغط الخلفي النوعي، حجم الحقنة. Record the reviewer's name and role in Appendix G §G.3.6.
- Record, per participant, **which column they actually read** and which language they wrote free-text answers in.
- Free-text answers stay in the original language in the raw data; translations are made only for quotation in §4.8, and each quotation is marked *(translated from Arabic)*.

---

## 4. Pilot — run this first, and do not skip it

**Two pilot participants**, matching the eligibility criteria, drawn from people who will *not* be in the main sample.

The pilot answers four questions and nothing else:
1. Does a card take 2–3 minutes to read, or 6? (If 6, the booklet is a 90-minute session and must be cut to 8 cards.)
2. Is any parameter name, unit, or Arabic term misread?
3. Does the SHAP/LIME block in Block 3 communicate, or does it get skipped?
4. Does anyone infer that cards differ in kind — i.e. does the blinding hold?

**Stop rule.** If a pilot participant works out that some cards are "verified" and others are not, the blinding has failed and the card layout must be revised before collection begins. Note the failure in §4.8 regardless.

Pilot data are reported as a pilot and never pooled into the main results. Budget one week for the pilot plus revisions.

---

## 5. The session — run of show

**Format.** One participant, one researcher, one room, in person, paper-based. Sixty to seventy-five minutes door to door. No group sessions: experts converge on each other's opinions, and the whole design depends on independent judgement.

**Setting.** At the participant's facility where possible, in a quiet room away from the machine floor. Phone on silent, agreed at the start.

### 5.1 Timing budget

| Phase | Minutes | Cumulative |
|---|---|---|
| 1. Welcome, study summary, consent | 6 | 6 |
| 2. Part 1 — background items | 4 | 10 |
| 3. Card-reading walkthrough (practice card) | 5 | 15 |
| 4. Part 2 — twelve cases (13 if the repeat probe is used) | 36 | 51 |
| 5. Break offered at card 6 | 3 | 54 |
| 6. Parts 3–5 — explanation, trust, adoption | 8 | 62 |
| 7. Part 6 — open questions | 7 | 69 |
| 8. Seal booklet, debrief, thanks | 8 | 77 |

If a session is running past 85 minutes, stop at the end of the current card, complete Parts 3–6, and record the number of cards completed. **A partially completed booklet is usable data**; a rushed one is not.

### 5.2 Facilitator script — phase by phase

The script exists because the researcher built the system. Left to improvise, any author defends their own work in the room. Read the bracketed lines close to verbatim.

**Phase 1 — Welcome and consent**

> "Thank you for the time. I am evaluating a software system that predicts the quality of injection-moulded parts from machine data, explains its predictions, and suggests parameter changes to correct bad cycles. I need the judgement of people who actually run the process — that is why you are here.
> There are no correct answers. If you think a recommendation is wrong, saying so is the most useful thing you can do today. I did build this system, so I will not comment on the cases while you work — not because I am being unhelpful, but because my opinion would contaminate yours."

Hand over the consent form. Give them time to read. Sign, countersign, **file the consent form in a separate folder from the booklets, immediately, in front of them.**

**Phase 2 — Part 1**
Hand over the booklet with the participant number already on the cover. Let them complete Part 1 unaided.

**Phase 3 — Practice card**
Use a **thirteenth card**, drawn from a *conforming* cycle the engine declined to modify (Tier 0) and never used in scoring. Walk through all five blocks. Confirm they can read the SHAP bar and the Δ column. Answer any question about *format*; answer no question about *content*.

> "Each card is one production cycle. This block is what the machine measured. This is what the system decided, and how confident it was. This block is why it decided that. This block is what it suggests changing. And this is what it expects to happen if you make those changes. Any questions about how to read a card?"

**Phase 4 — The twelve cases**
Hand cards **one at a time, in booklet-version order**. Collect each card before issuing the next.

> "Take card one. Read it, then fill in the block marked Case 1. When you finish a case, please don't go back — I would rather have your first professional reaction than a considered average."

Then say nothing. Do not react to ratings. Do not answer "what do you think?" — deflect once, warmly:

> "I'll tell you everything I think at the end, I promise. Right now yours is the one that counts."

Offer water and a three-minute break after card 6. Do not discuss the cases during the break.

**Phase 5 — Parts 3, 4, 5**
Leave all twelve cards on the table, face up, for these parts — they are explicitly *"across all twelve cases together"*.

**Phase 6 — Part 6, open questions**
If answers are one-word, prompt once, neutrally: *"Anything else on that one?"* Never suggest content. If the participant prefers to speak rather than write, offer to transcribe verbatim in their words and read it back for approval — record on the log sheet that Q1–Q3 were researcher-transcribed.

### 5.3 What the researcher must not do

- Not explain what SHAP or LIME are beyond "which parameters mattered most, and in which direction".
- Not mention that a second model checks the recommendations. **Not once, not in passing, not in the consent form.**
- Not indicate that cards differ in kind, or that any card repeats.
- Not correct, argue with, or "clarify" a participant's disagreement with a recommendation.
- Not let the participant see the booklet of anyone else, ever.

### 5.4 Sealing

At the end of Part 6, in front of the participant: check every page for completeness (blank items are fine and are recorded as blank — but a *skipped page* is usually an accident), seal the booklet in the envelope, write the participant number and date on the envelope.

### 5.5 Debrief — required, and only after sealing

Participants were deliberately not told that a verifier exists. That is defensible as a blinding measure only if it is disclosed afterwards. Hand over the debrief sheet (Arabic and English) and say:

> "One thing I held back, and I want to explain why. Some of the recommendations you saw are ones that a second, independently trained model agreed with. The rest are ones it did not. You weren't told which, because if I had told you, your ratings would have followed mine instead of your own judgement.
> The reason this matters: on the full test data, the system produces 140 recommendations and that second model confirms only 9 of them. The question my thesis is asking is whether an experienced engineer can tell those apart by reading them. Whatever you answered today is a real answer to that question — including if you rated them all the same, which is itself the finding.
> Nothing on any card you saw is a verified instruction. Please do not take any of it to a machine."

That last sentence is not optional. Offer to send a summary of results when the thesis is complete; record who wants one, on a list kept **separately** from the response data.

### 5.6 Session log sheet (researcher-completed, per session)

Participant number · date · start and end time · booklet version · language column used · location type (facility / university / other) · number of cards completed · break taken (Y/N) · interruptions · whether Q1–Q3 were transcribed · whether the participant noticed the repeat card · whether the participant asked about a verifier · anything said in the room that might have influenced answers, **including anything the researcher said and shouldn't have**.

The last field is the one that keeps the study honest. Fill it in immediately after the session, not that evening.

---

## 6. Data handling and analysis

### 6.1 Recording

One CSV row per participant, entered from the sealed booklets within 48 hours, by the researcher, then checked by a second pass against the paper on a different day.

| Field group | Fields |
|---|---|
| Identification | `participant_code` (P01…), `date`, `booklet_version`, `language_read`, `role`, `experience_band`, `machines_band`, `spc_familiarity`, `prior_ai_use` |
| Per case ×12 (×13 with the repeat probe) | `c{n}_c1` … `c{n}_c5` (1–5), `c{n}_c6` (yes/no), `c{n}_c7` (free text, original language), and the derived `c{n}_verifier_status` (confirmed / unconfirmed / repeat-of-{n}) |
| Explanation | `e1`…`e8` |
| Trust | `t1`…`t8` |
| Adoption | `a1`…`a5` |
| Open | `q1`, `q2`, `q3` (original language) |
| Session | `duration_min`, `cards_completed`, `noticed_repeat`, `transcribed_open` |

Blank responses are coded `NA` and are never imputed. Store the CSV in the thesis repo; store consent forms and the results-mailing list **outside** it, on paper, in a locked drawer.

### 6.2 Scoring rules — read this before touching the numbers

**Reverse-score T1, T2, T3.** They are distrust items from the Jian, Bisantz & Drury trust-in-automation scale (*deceptive*, *suspicious*, *wary*). A raw mean across T1–T8 without reversal is meaningless and would be an easy thing for an examiner to catch. Score `t_rev = 6 − raw`.

**T8 is not a trust item.** "I am familiar with this kind of system" is a familiarity/exposure item, not a component of the trust construct. Report it descriptively alongside the background items; **exclude it from any trust composite.**

**Cite the provenance of the borrowed scales in §4.8 and Appendix C**, and say which items were adapted:
- **E1–E8** — Hoffman et al., Explanation Satisfaction Scale, used essentially intact.
- **T1–T8** — Jian, Bisantz & Drury (2000), a subset of the 12-item scale.
- **A1–A5** — adapted from TAM-family constructs (usefulness, ease of learning, behavioural intention) plus two organisational-capacity items written for this study. **A1–A5 are not a validated instrument**; report items individually, never as a composite score.
- **C1–C7** — written for this study.

Using published scales is the right decision and materially strengthens the sub-study — but a borrowed scale reported without its citation and its reverse-scoring is worse than a home-made one.

### 6.3 Primary analysis — descriptive

**Descriptive analysis is the primary analysis by design, not by apology.** §6.4 explains why no test this design admits can do better.

1. **Condition means at two levels.** Per participant, mean C1–C5 across their 6 confirmed and 6 unconfirmed cards. **And per matched pair**, averaged across participants — the pair-level differences are the substantive comparison, because the pair is the unit that varies. Any repeat card is excluded here and used only in §6.5.
2. **The headline table.** Per item C1–C5: median and full 1–5 distribution, confirmed vs unconfirmed, plus both the per-participant and the per-pair differences as strips of individual points. **Show every point individually.** At this n, individual points are more honest and more informative than any summary statistic — and the spread across pairs is itself the evidence that case identity, not verifier status, drives much of the variation.
3. **C6, the behavioural item.** Proportion of "yes, I would act" — confirmed vs unconfirmed, overall and per participant. Report as counts out of the actual denominator (e.g. "31 of 50 confirmed-card responses"), never as a bare percentage.
4. **Diverging stacked bar charts** for E1–E8, T1–T8 (post-reversal, with T8 shown separately and labelled), A1–A5.
5. **Free text.** Thematic coding of C7, Q1–Q3 by two coders where a second reader is available; if only the researcher codes, say so and report the codebook. Q3 ("were any recommendations obviously wrong?") is cross-tabulated against verifier status — an expert independently flagging an unconfirmed recipe as wrong is a finding worth a paragraph of its own.

### 6.4 Significance testing — withdrawn, and why *(rewritten in Draft 2)*

**Draft 1 recommended one exploratory Wilcoxon on the per-participant paired differences. That recommendation is withdrawn.** A Monte Carlo over 400 simulated studies with a true effect of exactly zero found it returns *p* < 0.05 in **47.5%** of them.

The mechanism is structural, not statistical bad luck. Every participant reads the **same** printed cards, so a case-level idiosyncrasy — one confirmed recipe that happens to be more appealing than its matched partner, for reasons unrelated to the verifier — is identical for all participants. The paired test sees unanimous agreement and reads it as a status effect. It is really one card. The inflation tracks case heterogeneity directly: 2.0% when all cases are identical, 17.0%, 47.0%, and 70.5% as between-case SD rises to 0.15, 0.35, 0.60.

**If a test is reported at all, it is the pair-level one:** Wilcoxon signed-rank over the 6 matched-pair differences, two-sided, α = 0.05, pre-declared in §3.9.6 before collection begins. It holds its error rate (2.5%) but reaches only **33.8%** power for a half-point effect. A null result from it is uninformative and must not be written as evidence of no difference.

**The honest position, and the one to write:** this design describes. It does not adjudicate. The thesis's original §3.9.6 statement — no significance testing — is correct and should stay, now supported by a design check rather than by a sample-size intuition alone.

A flat descriptive pattern is not a null finding to be buried. Given what §4.5 reports, it is the expected result and the one that carries the argument.

### 6.5 Instrument-quality measures

- **Intra-rater consistency** from the repeat probe, if the 13-card configuration is used: per participant, mean absolute difference across C1–C5 between the twin cards. Report the distribution. Participants with mean |Δ| > **1.5** are flagged in the results table, not excluded. *(Draft 1 used 1.0; a perfectly consistent rater averages 0.687, and 7.9% of them exceed 1.0 by chance alone.)* Reporting the distribution and flagging no one is also defensible — the number is descriptive, not a gate.
- **Inter-rater agreement** across participants on each case, C1–C5: intraclass correlation or Krippendorff's α, reported with the caveat that both are unstable at this n. Low agreement is itself a finding — it means expert judgement on these recipes is not consensual, which bears directly on whether expert review could substitute for the verifier.
- **Internal consistency:** Cronbach's α for E1–E8 and for T1–T7(rev). Report only if n ≥ 10, with a confidence interval, described as indicative.

### 6.6 What must be stated in §4.8 regardless of outcome

- The 6:6 confirmed/unconfirmed ratio **is not the operational base rate** of 6.43%. Participants saw confirmed recommendations at roughly eight times their real prevalence. Say this in the results section, not only in the limitations.
- **The case-level confound and the power ceiling.** State that all participants viewed one shared card set, that this rules out a participant-level test, and that the pair-level alternative reaches ~34% power. An examiner who spots the confound unaided will trust everything else less.
- Realised match quality per pair, and the class balance across pairs.
- Realised n, role distribution, and the recruitment declines.
- Order/version assignment as realised.
- Any session where the log sheet records researcher influence.

---

## 7. Ethics and governance

### 7.1 Approval
Obtain written approval from the PPU research ethics committee (or the College of IT and Computer Engineering's equivalent) **before recruitment**, not before analysis. File the approval reference in Appendix C.

### 7.2 Consent
The booklet's consent page covers purpose, voluntariness, confidentiality, data use, absence of risk and of incentive. It is adequate. Two operational additions:
- Consent forms are signed in duplicate and **stored physically apart from the response booklets**, so that no one holding the data can re-identify a participant.
- Neither the participant's name nor their employer appears in the thesis, in any figure, or in any quoted free-text answer. Scrub company-identifying details from quotations before they go in the document — machine models and product names identify a facility in a sector this small.

### 7.3 The employer-route problem
Recruiting through the plant manager is the practical route and it creates a pressure the consent form cannot dissolve: an employee whose manager arranged the session may not feel free to decline. Mitigate it and record the mitigation:
- The manager is told *who was invited*, never *who participated* or *what anyone answered*.
- The invitation is issued to the individual privately, and the researcher states aloud at the start that the manager will not be told whether they took part.
- No session is run in the manager's presence or within earshot.

### 7.4 Withholding the verifier
Withholding the verdict is a blinding measure, not deception about risk: participants are told accurately what the study is, what they will do, and what will be done with their answers. It is justified because disclosure would destroy the measurement, it exposes participants to no harm, and it is fully disclosed at debrief (§5.5). **State this justification explicitly in Appendix C** — an examiner is entitled to see that the choice was reasoned rather than convenient.

### 7.5 Retention
Booklets and consent forms retained for the period the university requires, then destroyed. The anonymised CSV may be retained indefinitely for publication. Say which is which in the consent page if the university's policy requires a stated period.

---

## 8. Timeline

| Week | Activity | Output |
|---|---|---|
| 1 | Ethics submission; card generator written; 12 cards + practice card rendered; Arabic terminology review | Approval submitted, materials v1 |
| 2 | Pilot ×2; revise cards and timing; freeze materials | Materials v2, pilot note |
| 3–5 | Main collection, 10–12 sessions | Sealed booklets, session logs |
| 6 | Data entry + second-pass check; free-text coding | `expert_eval_responses.csv`, codebook |
| 7 | Analysis, figures, tables | Table 4.25, Figure 4.16, §4.8 draft |
| 8 | Rewrite §3.9.6, §4.8, Appendix C, Appendix G §G.3.6; supervisor review | Thesis text updated |

Sessions cluster around facility availability rather than spreading evenly; assume the three collection weeks are half-full and plan a fourth as slack.

---

## 9. Thesis text that must change

| Location | Current state | Required change |
|---|---|---|
| §3.9.6 | 2 cases, "at least one confirmed and one unconfirmed"; constructs C1–C4 | 12 cards, 6 matched pairs; the four construct blocks; the design check that justifies keeping the no-testing position |
| §3.9.6 | "no significance testing is performed" | Retain the position; add the one pre-declared exploratory Wilcoxon with its rationale and its caveat |
| §4.8 | Placeholder; describes C1–C4 and the 2-case pair | Rewrite against the delivered instrument; add base-rate over-representation, match quality, realised order |
| Appendix C | 2-case instrument, 20–25 min, items O1–O5 | Replace with the delivered booklet in full; keep the administration notes, updated; add scale provenance and reverse-scoring |
| Appendix G §G.3.6 | Translation placeholder | Record the Arabic reviewer, their role, and the review procedure |
| §5.4 | Discussion of expert results | Write against the realised finding; the "experts cannot distinguish" case connects directly to §5.2.4 |

**Also worth resolving while you are in these files:** `paper2.tex` calls the confirmed worked case **test index 8**, while `ch4.tex` and `counterfactual_cases.json` both call it **test index 39** — with identical parameter values in all three. One of them is wrong, and it is almost certainly the paper. Fix it before either document goes further, and make sure the case card set uses index 39.

---

## 10. Risks and contingencies

| Risk | Likelihood | Response |
|---|---|---|
| Fewer than 6 participants | Moderate | Report as an instrument pilot; move the sub-study to §6.4 as planned work. **Do not** report a designed-but-unrun study as run — the thesis already commits to this in §4.8. |
| Sessions overrun badly | Moderate | Six pairs is already the floor: dropping to five makes the pair-level comparison arithmetically incapable of significance. Shorten Part 5 or the practice walkthrough instead, and never mid-collection — changing the design partway through creates two incomparable samples. |
| Blinding fails in the pilot | Low–moderate | Revise card layout; re-pilot with one fresh participant; report the failure either way |
| A participant recognises the dataset (road lenses, iGuzzini) | Low | Not disqualifying. Record it; note it in §4.8 |
| Manager pressure suspected | Low | Record on the log sheet; consider excluding the session and say why |
| Participant asks for the "right answer" mid-session | High | Deflect once with the scripted line; deliver fully at debrief |
| Free-text answers are uniformly blank | Moderate | Offer transcription from the first case onward for that participant; record it |

---

## 11. One-paragraph summary for the supervisor

Twelve printed case cards, each one non-conforming production cycle with its classification, its SHAP/LIME explanation, and the system's recommended parameter adjustments. Six were confirmed by the independent verifier and six were not; the two sets are matched pair by pair on defect class and confidence so that the only systematic difference between them is the verdict, and the verdict is withheld from the participant, who is not told a verifier exists. Ten to twelve domain experts each rate every card on five Likert items plus a yes/no *would you act on this*, then rate the explanations, their trust in the system, and its adoption feasibility.

The analysis is descriptive. A dry run of the whole study established that no significance test this design admits is both valid and adequately powered — the natural participant-level test is wrong half the time, because all participants read one shared card set, and the correctly specified pair-level alternative reaches about a third of conventional power at the ceiling the data impose. That is a limit worth stating plainly rather than working around, because the question does not need a *p*-value: can an experienced process engineer tell a corroborated recommendation from an uncorroborated one by reading it? If the answer is no — which the quantitative chapters predict — then the share of uncorroborated recipes these experts say they would act on is the strongest available evidence that this class of system must show the operator its verification status rather than presenting every recipe in the same confident voice.
