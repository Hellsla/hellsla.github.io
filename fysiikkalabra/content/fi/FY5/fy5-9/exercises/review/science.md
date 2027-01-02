VERDICT: PASS
CONTENT-HASH: 3541343df0bdddd1
SCOPE: delta added-exercise from 01bfbee186957ee3 base 9c37f44451b9

## Blocking
- none

## Polish
- solutions.md:269 — the check only repeats the division — add the neighbouring case: 24 periods give about 0.0104 s, which exceeds the limit, so 25 is the smallest number.

## Checked
- L1-11: 0.2 s / 20 = 0.01 s, T = 36.0 s / 20 = 1.80 s; the uncertainty of one timing is divided by the exact count; one significant figure is right.
- L1-11 mistakes: 0.2 s (whole time), 1.8 s (T itself), 4.0 s (multiplied) each match their feedback.
- L2-10: N ≥ 0.25 s / 0.01 s = 25; the boundary "enintään" includes 25; 24 is outside the tolerance (24.75–25.25) and is caught as a mistake (0.0104 s).
- Hand-timing uncertainties 0.2 s and 0.25 s are realistic and agree with the guardrails.
- answers.py lines for both tasks agree with my own values and the keys.
