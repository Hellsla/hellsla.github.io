VERDICT: PASS
CONTENT-HASH: 84c17a93faa5c5f0
SCOPE: delta added-exercise from 0c2a11066632d70a base 9c37f44451b9

## Blocking
None.

## Polish
- solutions.md:275 (L2-12) — the answer does not say why it has two figures — add that the flux 0,090 µWb has two.

## Checked
- Previous Blocking finding (L2-12, mistake 0.14) fixed: 12 · 130 kHz · 0.090 µWb = 0.1404 V, and the feedback now names the missing factor 2π and gives the right formula.
- L2-12, mistake 5.9: 5.88 V with the 4.0 mm flux; the feedback names that cause.
- L2-12, mistake 0.074: 0.0735 V for one turn; the feedback names the missing N = 12.
- L2-12 recomputed: e₀ = 12 · 2π · 130 kHz · 0.090 µWb = 0.8822 V (answer 0.88, answers.py 0.882159); below 1.0 V, so no charging.
- L2-12 check row: 0.090 : 0.60 = 15 %, and 15 % of 5.88 V is 0.88 V.
- L1-09: alternating current, changing flux, induced voltage; a steady current induces none. One correct option.
- L1-10: height, current and frequency fixed, so a smaller flux gives a smaller e₀. One correct option.
- L2-11: steady current, constant flux, no eddy currents, so no induction heating; magnetised steel does not change that. One correct option.
- Scope: induction, e₀ = N · 2πf · Φ₀ and eddy currents are all in the lesson.
