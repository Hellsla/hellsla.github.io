VERDICT: FAIL
CONTENT-HASH: a79239de07b4dff3

## Blocking
- exercises.json:32 (L1-03, mistake 100) — **A**, definition: "Tämä on lämpö kohtaan B asti." The 100 J is thermal energy that friction has produced, not heat; heat is energy in transfer because of a temperature difference — "Tämä on lämpöenergia kohtaan B asti."
- exercises.json:361 (L3-01, mistake 1200) — **A**, definition: "Osa energiasta on jo lämpöä kohdassa B." This presents heat as a form of energy a body holds, against the task and its solution — "Osa energiasta on jo lämpöenergiaa kohdassa B."

## Polish
- exercises.json:373 (L3-02 mistake feedback) — "Kysytään lämmöksi muuttunutta": the task says lämpöenergia — "Kysytään lämpöenergiaksi muuttunutta energiaa" (C).
- exercises.json (L1-05, L2-02 mistake feedback) — "kitkan energian": friction has no energy — "kitkan lämpöenergiaksi muuttaman energian" (C).
- solutions.md:320 (L3-05) — "Lämpöenergiaa ei saa takaisin hyödylliseen muotoon" is too absolute: in L3-03 thermal energy becomes electricity — "on vaikea saada takaisin" (C).

## Checked
- All 17 numeric answers recomputed from the task texts with my own formulas: 50, 239, 200, 510 J, 86.8 MJ, 850 J, 3.0 kJ, 360 J, 29 000 J, 60 %, 20 J, 43 kJ, 14.3 %, 900 J, 3.36 J, 39.2 %, 4.86 MJ; exercises.json, answers.py and solutions agree.
- Every mistake value comes from the error its feedback names.
- Side results: 218 GJ per person, over 70 PJ replaced, 399 PJ = 33.25 %, over 190 PJ hydro and wind, 86 % and 2.8 %.
- L1-11: 64.8 MJ, factor 6.5 above 3, so 10^8 J, also for 0.8–1.5 kg logs.
- Multiple choice: one correct option each; the true/false key 1, 3, 5 true is right.
- Data of `kitka-pylvaat` (700/0, 300/300, 0/500 J), read from its generator, match the tasks; its colours match the solutions.
- Rounded answers stay inside the tolerances; rounding reasons name the limiting datum.
- Scope: energy balances only; no expressions for E_k or E_p.
