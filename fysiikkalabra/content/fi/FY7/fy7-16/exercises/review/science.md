VERDICT: FAIL
CONTENT-HASH: 447acb5bcb3d4b45

## Blocking
- exercises.json:435-436 (L2-12, mistake 0.14) — A, wrong feedback. 0.14 V is 12 · 130·10³ Hz · 0.090·10⁻⁶ Wb = 0.1404 V, that is, the factor 2π is missing. The feedback tells the student to check the distance, the unit conversions and the number of turns, which are all right in this answer, and never mentions 2π — give this value its own feedback, in the form an earlier task of this file uses (line 184): "Tarkista tekijä $2\pi$. Taajuus ja kulmataajuus ovat eri suureita." This changes what the feedback says, not the task, the answer or the solution.

## Polish
- exercises.json:426-432 (L2-12, mistakes 5.9 and 0.074) — the shared feedback contains the right cause among others: 5.9 V is the flux at 4.0 mm, 0.074 V lacks the 12 turns — name only that cause in each.
- solutions.md:275 (L2-12) — the answer does not say why it has two figures — add that the flux 0,090 µWb has two.

## Checked
- L1-09: alternating current, changing flux, induced voltage; steady current gives none. One correct option.
- L1-10: height, current and frequency fixed, so a smaller flux through the coil gives a smaller e₀. One correct option.
- L2-11: a steady current gives constant flux, no eddy currents, no induction heating; magnetised steel does not change that. One correct option.
- L2-12 recomputed: e₀ = 12 · 2π · 130 kHz · 0.090 µWb = 0.8822 V (answer 0.88, answers.py 0.882159); below 1.0 V, so no charging.
- L2-12 check row: 0.090 / 0.60 = 15 %, 5.88 V at 4.0 mm, 15 % of it 0.88 V. Right.
- L2-12 mistake values: 5.88, 0.0735 and 0.1404 V reproduced.
