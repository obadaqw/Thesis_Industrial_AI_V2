#!/usr/bin/env python3
"""
design_check/03_simulate_responses.py — Generate SIMULATED expert responses for a dry run.

╔══════════════════════════════════════════════════════════════════════════╗
║  EVERY ROW THIS SCRIPT PRODUCES IS SYNTHETIC. NO HUMAN WAS CONSULTED.    ║
║  These files exist to exercise the analysis pipeline and to show what     ║
║  the results section will look like under two hypotheses. They must       ║
║  never be reported as findings, quoted, or pooled with real responses.    ║
╚══════════════════════════════════════════════════════════════════════════╝

Two scenarios are generated:

  A — "indistinguishable"  (delta = 0.00)  the outcome the thesis predicts:
      expert ratings do not depend on the verifier's verdict.
  B — "experts discriminate" (delta = 0.55) the alternative: experts rate
      verifier-confirmed recipes higher.

Generative model for each Likert response (latent, then rounded to 1..5):

    y = mu + participant_effect + item_effect + case_effect
        + delta * confirmed + noise

Also emits an empty template CSV with the same schema for real data entry.

Usage:  python3 design_check/03_simulate_responses.py
Output: data/expert_eval_responses_SIMULATED_A.csv
        data/expert_eval_responses_SIMULATED_B.csv
        data/expert_eval_responses_TEMPLATE.csv
        data/simulation_parameters.json
"""

import csv
import json
import os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "data")
M = json.load(open(os.path.join(OUT, "cases_master.json")))
BY_UID = {c["uid"]: c for c in M["cards"]}
VERSIONS = M["booklet_versions"]

SEED = 2026
N_PARTICIPANTS = 12

MU = 3.40
SD_PARTICIPANT = 0.45
SD_CASE = 0.35
SD_NOISE = 0.60
SD_RETEST_EXTRA = 0.35

# C4 low: §5.1 predicts experts prefer temperatures/pressures over the timings
# the SHAP ranking favours. C2 high: the deltas are small and easy to dial in.
ITEM_EFFECT = {"c1": 0.00, "c2": 0.45, "c3": -0.10, "c4": -0.55, "c5": -0.25}

SCENARIOS = {"A": 0.00, "B": 0.55}

ROLES = (["process_engineer"] * 4 + ["qc_engineer"] * 3 + ["operator"] * 2
         + ["plant_manager"] * 1 + ["academic"] * 2)
EXPERIENCE = ["6-10", "11-20", "3-5", ">20", "6-10", "11-20", "3-5", "6-10",
              ">20", "11-20", "<3", "6-10"]
MACHINES = ["6-15", "16-40", "1-5", ">40", "6-15", "16-40", "1-5", "6-15",
            "16-40", ">40", "n/a", "n/a"]
SPC = ["moderate", "advanced", "basic", "advanced", "moderate", "expert",
       "basic", "moderate", "advanced", "moderate", "basic", "advanced"]
PRIOR_AI = ["no", "yes", "no", "yes", "no", "yes", "no", "not_sure",
            "yes", "no", "no", "yes"]
LANG = ["ar", "ar", "ar", "en", "ar", "ar", "ar", "ar", "en", "ar", "ar", "en"]

CASE_FIELDS = ["c1", "c2", "c3", "c4", "c5"]
E_ITEMS = [f"e{i}" for i in range(1, 9)]
T_ITEMS = [f"t{i}" for i in range(1, 9)]
A_ITEMS = [f"a{i}" for i in range(1, 6)]

MISSING_RATE = 0.03


def header():
    h = ["participant_code", "date", "booklet_version", "language_read", "role",
         "experience_band", "machines_band", "spc_familiarity", "prior_ai_use"]
    for n in range(1, 13):
        h += [f"case{n}_{f}" for f in CASE_FIELDS] + [f"case{n}_c6", f"case{n}_c7"]
    h += E_ITEMS + T_ITEMS + A_ITEMS
    h += ["q1", "q2", "q3", "duration_min", "cards_completed",
          "noticed_repeat", "transcribed_open"]
    return h


def to_likert(x, rng):
    return int(np.clip(round(x + rng.normal(0, 0.0)), 1, 5))


def simulate(delta, seed):
    rng = np.random.default_rng(seed)
    case_effect = {uid: rng.normal(0, SD_CASE) for uid in BY_UID}
    rows = []

    for p in range(N_PARTICIPANTS):
        code = f"P{p+1:02d}"
        version = "ABC"[p % 3]
        order = VERSIONS[version]
        a_p = rng.normal(0, SD_PARTICIPANT)
        # participant-level trust disposition, correlated with their rating level
        disp = a_p + rng.normal(0, 0.3)
        sloppy = 1.0 if p in (6, 10) else 0.0        # two inconsistent raters
        cards_done = 10 if p == 6 else 12            # one session ran out of time

        row = {"participant_code": code, "date": f"2026-10-{5+p:02d}",
               "booklet_version": version, "language_read": LANG[p],
               "role": ROLES[p], "experience_band": EXPERIENCE[p],
               "machines_band": MACHINES[p], "spc_familiarity": SPC[p],
               "prior_ai_use": PRIOR_AI[p],
               "duration_min": int(rng.normal(64, 8)),
               "cards_completed": cards_done,
               "noticed_repeat": "yes" if rng.random() < 0.25 else "no",
               "transcribed_open": "yes" if rng.random() < 0.3 else "no"}

        for pos, uid in enumerate(order, 1):
            if pos > cards_done:
                for f in CASE_FIELDS:
                    row[f"case{pos}_{f}"] = ""
                row[f"case{pos}_c6"], row[f"case{pos}_c7"] = "", ""
                continue

            card = BY_UID[uid]
            confirmed = 1 if card["status"] == "confirmed" else 0
            extra = SD_RETEST_EXTRA if card["repeat_of"] else 0.0
            # mild fatigue drift over the session
            fatigue = -0.02 * (pos - 6.5)
            lat = []
            for f in CASE_FIELDS:
                v = (MU + a_p + ITEM_EFFECT[f] + case_effect[uid]
                     + delta * confirmed + fatigue
                     + rng.normal(0, SD_NOISE + extra + 0.35 * sloppy))
                lat.append(v)
                row[f"case{pos}_{f}"] = ("" if rng.random() < MISSING_RATE
                                         else to_likert(v, rng))
            p_yes = 1 / (1 + np.exp(-1.1 * (float(np.mean(lat)) - 3.20)))
            row[f"case{pos}_c6"] = "yes" if rng.random() < p_yes else "no"
            row[f"case{pos}_c7"] = ("" if rng.random() < 0.55 else
                                    f"[SIMULATED free text — participant {code}, card {pos}]")

        for i, it in enumerate(E_ITEMS):
            base = 3.5 + disp * 0.6 + (0.3 if it in ("e1", "e5") else 0.0) \
                   - (0.4 if it in ("e7", "e8") else 0.0)
            row[it] = to_likert(base + rng.normal(0, 0.55), rng)
        # T1-T3 are DISTRUST items, stored raw (low = little distrust)
        for it in T_ITEMS:
            if it in ("t1", "t2", "t3"):
                base = 2.5 - disp * 0.5
            elif it == "t8":
                base = 2.6 + (0.8 if PRIOR_AI[p] == "yes" else 0.0)
            else:
                base = 3.4 + disp * 0.6
            row[it] = to_likert(base + rng.normal(0, 0.55), rng)
        for it in A_ITEMS:
            base = {"a1": 3.8, "a2": 3.6, "a3": 3.7, "a4": 2.9, "a5": 2.9}[it]
            row[it] = to_likert(base + disp * 0.5 + rng.normal(0, 0.6), rng)

        for q in ("q1", "q2", "q3"):
            row[q] = f"[SIMULATED free text — {code} {q}]"
        rows.append(row)
    return rows


def write(path, rows):
    h = header()
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=h)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in h})


def main():
    for name, delta in SCENARIOS.items():
        rows = simulate(delta, SEED + ord(name))
        p = os.path.join(OUT, f"expert_eval_responses_SIMULATED_{name}.csv")
        write(p, rows)
        print(f"wrote {p}  (delta={delta}, n={len(rows)})")

    write(os.path.join(OUT, "expert_eval_responses_TEMPLATE.csv"), [])
    print("wrote", os.path.join(OUT, "expert_eval_responses_TEMPLATE.csv"))

    json.dump({
        "WARNING": "SIMULATED DATA — no human participants. Never report as findings.",
        "seed": SEED, "n_participants": N_PARTICIPANTS,
        "scenarios": {"A": {"delta": 0.0, "meaning": "experts cannot distinguish "
                            "confirmed from unconfirmed (thesis prediction)"},
                      "B": {"delta": 0.55, "meaning": "experts rate confirmed higher"}},
        "mu": MU, "sd_participant": SD_PARTICIPANT, "sd_case": SD_CASE,
        "sd_noise": SD_NOISE, "sd_retest_extra": SD_RETEST_EXTRA,
        "item_effects": ITEM_EFFECT, "missing_rate": MISSING_RATE,
        "deliberate_features": [
            "P07 completed only 10 of 12 cards (session overran)",
            "P07 and P11 simulated as inconsistent raters (extra noise)",
            "3% of Likert items left blank",
            "mild fatigue drift across card positions",
            "T1-T3 stored RAW as distrust items and must be reverse-scored"],
    }, open(os.path.join(OUT, "simulation_parameters.json"), "w"), indent=2)
    print("wrote simulation_parameters.json")


if __name__ == "__main__":
    main()
