# File Index

| File | What it is | Real or simulated |
|---|---|---|
| **`EXPERT_EVALUATION_DATA_ENTRY_ASRUN.xlsx`** | **The file to fill in — matches the study as actually run (12 cases, no verifier split)** | Real |
| `EXPERT_EVALUATION_DATA_ENTRY.xlsx` | For the matched-pair design, which was NOT administered. Do not use for your data | Real |
| `README.md` | Run order, layout, provenance warnings | — |
| **docs/** | | |
| `WRITING_NOW.md` | **How to write §4.8 today, with or without data** | Real |
| `SIMULATION_REPORT.md` | **Start here.** What the dry run found and what it changed | Findings real; responses simulated |
| `expert_evaluation_protocol_v2.md` | The run protocol, revised after the dry run | Real |
| `section_4_8_DRAFT_SIMULATED.md` | §4.8 skeleton with `[SIM: …]` placeholders | Structure real, numbers simulated |
| `FILE_INDEX.md` | This file | — |
| **materials/** — print these | | |
| `case_cards_vA/B/C.pdf` | 12 bilingual A4 case cards, one per page, per booklet version | Real cases |
| `practice_card.pdf` | Walkthrough card, not scored | Real |
| `session_log_sheet.pdf` | Researcher-completed, one per session | Real |
| `debrief_sheet.pdf` | Bilingual, handed over after the booklet is sealed | Real |
| `answer_key_DO_NOT_PRINT.csv` | Card → verifier status map. Keep out of the session room | Real |
| `recruitment_log.csv` | Empty template | Real |
| **data/** | | |
| `cases_master.json` | The 12 cards, matched pairs, three booklet orders | Real |
| `case_pool.json` | Every resolved test-split case with its verdict | Real |
| `rca_summary.json` | Resolution and confirmation rates for the reproduction | Real |
| `expert_eval_responses_TEMPLATE.csv` | Flat CSV schema — only if you prefer CSV to the workbook | Real |
| `expert_eval_responses_SIMULATED_A.csv` | 12 fake participants, zero true effect | **SIMULATED** |
| `expert_eval_responses_SIMULATED_B.csv` | 12 fake participants, +0.55 effect | **SIMULATED** |
| `simulation_parameters.json` | The generative model behind the fake data | — |
| **analysis/** | | |
| `design_check.json` | Estimator error rates — the 47.5% finding | Real |
| `pair_count_check.json` | Pairs needed for a valid test, against the 9-case ceiling | Real |
| `results_scenarioA/B.json` | Full analysis output | **SIMULATED** |
| `table_4_25_likert_*.csv` | Response distribution by item and status | **SIMULATED** |
| `table_4_26_paired_*.csv` | Per-item paired differences | **SIMULATED** |
| **figures/** | | |
| `fig_design_check.png` | False-positive rate and power by estimator | Real |
| `fig_pair_count.png` | Power vs number of matched pairs | Real |
| `fig_paired_*.png` | Per-participant paired differences | **SIMULATED** |
| `fig_diverging_*.png` | E / T / A Likert distributions | **SIMULATED** |
| `fig_c6_*.png` | Behavioural intention by verifier status | **SIMULATED** |
| **scripts/** | `01`–`13` plus `workbook_io.py`, see README | Real |
