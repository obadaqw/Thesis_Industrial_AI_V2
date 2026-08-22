# Writing §4.8 Before the Data Exists

**The problem you actually have.** You are blocked on writing because §4.8 is empty. Filling
the spreadsheet with generated responses feels like it unblocks the writing. It does not —
it produces a section you would have to delete later, and it puts fabricated numbers into a
document you will defend in front of a committee.

**The section is writable today.** Roughly 90% of §4.8 does not depend on which way the
numbers fall: the participants and procedure, the instrument and case set, the analysis
approach, the base-rate declaration, the threats to validity, and the interpretive framing
for *both* possible outcomes. Only the figures themselves are unknown, and those go in as
marked placeholders — which is standard thesis practice and is what your repo already does
with `\needsdone{}`.

---

## Step 1 — Decide which version you are writing

| | **Version A — responses will be collected** | **Version B — they will not, before submission** |
|---|---|---|
| When | Sessions can realistically happen 3–5 weeks before your deadline | Recruitment cannot close in time, or ethics approval will not land |
| §4.8 | Written now with placeholders, filled in later | **Deleted** |
| §6.4 | Unchanged | Gains the "planned work" passage below |
| Appendix C | The instrument, as designed | The instrument, as designed — unchanged |
| What you claim | A small descriptive sub-study | A designed and instrumented sub-study, not yet run |

**Version B is not a failure.** A designed instrument, a justified case set, a pre-declared
analysis plan and a simulation-based design check are a real methodological contribution.
Reporting them honestly as unexecuted is stronger than reporting twelve invented experts,
and it is the option your own §4.8 placeholder already commits you to.

You do not have to decide today. Write Version A's prose now; if the sessions do not happen,
swap in Version B's passage and delete the section. The work is not wasted either way,
because the instrument description moves wholesale into Appendix C.

---

## Step 2A — Writing §4.8 now (responses expected)

Start from `docs/section_4_8_DRAFT_SIMULATED.md`. It has 37 `[SIM: …]` markers and 5
`[INSERT: …]` markers. Everything else is finished prose you can edit in your own voice.

**Write these sections completely today — they do not depend on the data:**

- §4.8.2 Instrument and Case Set — the six matched pairs, what was suppressed on each card,
  the base-rate declaration, the class imbalance
- §4.8.3 Analysis — the scoring rules, the pair as unit of analysis, why no significance test
- §4.8.8 Threats to Validity — all six, complete

**Write these with both endings drafted:**

- §4.8.4 carries `[IF THE PATTERN IS FLAT]` and `[IF THE PATTERN IS RELIABLE]`. Write both.
  Delete the wrong one when you know. The flat version is the one §4.5 predicts.
- §4.8.7 carries `[IF HIGH]` and `[IF LOW]` for rater agreement. Same approach.

**Leave only the numbers open.** Where the draft says `[SIM: 3.44]`, write
`\needsdone{[mean C1–C5, confirmed]}` in the LaTeX so your existing placeholder machinery
catches it.

### Where each placeholder gets its value

| Placeholder in the draft | Comes from |
|---|---|
| Participant counts, roles, experience, language | `analysis/results_<label>.json` → `roles`, `experience`, `language_read` |
| Mean C1–C5 by status | → `overall_mean_confirmed` / `overall_mean_unconfirmed` |
| Per-pair differences | → `paired_differences_by_case_pair` |
| Pair-level test | → `PRIMARY_wilcoxon_pair_level` |
| C6 counts and proportions | → `c6_would_act` |
| E / T / A medians and distributions | → `explanation_E`, `trust_T_raw`, `adoption_A` |
| ICC, Cronbach's α | → `inter_rater_icc2k`, `cronbach_alpha` |
| Table 4.25 | `analysis/table_4_25_likert_<label>.csv` |
| Table 4.26 | `analysis/table_4_26_paired_<label>.csv` |
| Figures 4.16–4.18 | `figures/fig_paired_*.png`, `fig_c6_*.png`, `fig_diverging_*.png` |
| Match distances, class balance | `data/cases_master.json` → `pairs` |
| Recruitment route, declines, dates | Your recruitment log and session log sheets |

One command produces all of it:

```bash
python3 scripts/04_analyze.py EXPERT_EVALUATION_DATA_ENTRY.xlsx real
```

### Before submitting, prove no placeholder survived

```bash
python3 scripts/10_check_placeholders.py thesis_latex/chapters/ch4.tex
```

It exits non-zero if any `[SIM:`, `[INSERT:`, `[IF `, or `needsdone` marker remains. Run it
on every chapter you touch, not only this one.

---

## Step 2B — If responses will not be collected

Delete §4.8 in its entirety. Do not leave a stub, and do not report the sub-study in the
results chapter in any form. Then add the following to §6.4 (Future Work), adapting the
bracketed clause:

> **Expert evaluation of output credibility.** The central claim of §4.5 — that nothing on the
> face of a counterfactual recipe distinguishes one an independent verifier corroborates from
> one it does not — is a claim about human readers, and this work did not test it against
> human readers. An instrument was designed for that purpose and is reproduced in full in
> Appendix C: twelve case cards drawn from the held-out test split, forming six pairs matched
> on defect class and model confidence, one member of each pair verifier-confirmed and the
> other not, with the verdict withheld from the participant. Domain experts rate each
> recommendation on technical soundness, implementability, magnitude, parameter selection and
> expected effect, and state whether they would act on it on a running machine.
>
> The instrument was not administered. \needsdone{[State the reason: recruitment could not be
> completed within the submission window / ethics approval was not obtained in time.]} It is
> reproduced rather than omitted so that the design is auditable and the study replicable, and
> because two of its properties were established in advance and constrain any future execution.
>
> First, the case set is bounded by the data: only nine verifier-confirmed recommendations exist
> on the test split, so a matched-pair design admits at most nine pairs. Second, a
> simulation-based design check (Appendix \needsdone{[X]}) established that a participant-level
> paired test is confounded in this design — all participants view one shared card set, so
> case idiosyncrasy is indistinguishable from verifier status, and the test returns a false
> positive in 47.5% of simulated studies with no true effect. The correctly specified
> pair-level alternative holds its error rate but reaches only 33.8% power at six pairs and
> 74.8% at the nine-pair ceiling. Any execution of this sub-study is therefore descriptive by
> construction, and should be planned as such rather than discovering the limit afterwards.
>
> The measurement of greatest value is the behavioural item: the proportion of
> verifier-unconfirmed recommendations that experienced practitioners would act on. That
> proportion is what converts the over-reliance argument of §5.2.4 from an appeal to the
> human-factors literature into a measured property of this system, and it remains the single
> most useful thing a successor study could collect.

Then add one sentence to §3.9.6 so the methodology chapter and the results chapter agree:

> The sub-study specified here was designed and instrumented but not administered; see §6.4.

And check Appendix C's opening still reads correctly — it already says the instrument is
*"reproduced in full whether or not responses were collected"*, which is exactly right.

---

## Step 3 — What to do about the auto-filled workbook

Delete it. Not archive, not rename — delete, so that no later version of you finds a
spreadsheet full of plausible numbers and wonders whether it was real.

If you want a filled workbook to develop the analysis against, use the labelled simulator:

```bash
python3 scripts/03_simulate_responses.py          # writes the two SIMULATED CSVs
python3 scripts/04_analyze.py data/expert_eval_responses_SIMULATED_A.csv scenarioA
```

Those files say `SIMULATED` in their name, their header, and every output they produce. That
is the difference that matters — not the quality of the numbers, but whether the file can ever
be mistaken for evidence.

---

## The honest framing for your defence

If a committee member asks why the sub-study is small, descriptive, or unrun, the answer is
already strong:

> The instrument was designed against published scales, the case set was matched pair by pair,
> and the analysis plan was checked by simulation before any participant was approached. That
> check found that the test we had planned would have been wrong half the time, and that the
> card set we had planned made a valid test arithmetically impossible. Both were corrected
> before collection rather than discovered after it.

That is a better story than a table of twelve results, and it is true.
