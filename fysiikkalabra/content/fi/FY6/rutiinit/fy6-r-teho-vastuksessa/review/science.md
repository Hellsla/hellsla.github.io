VERDICT: PASS
CONTENT-HASH: 7ceb96ff39640c12

## Blocking
None.

## Polish
- fi and en `virrasta`: the principle (Joule's law) names the energy change; adding that power is voltage times current would lead into the formula step.

## Checked
- Round 2. All 900 generated rows (`rutiini.py review`) and every hand test recomputed from my own formulas with exact decimals (`/tmp/claude-0/s/042844630343/scratchpad/sciA/recomp2full.py`): 0 mismatches in answers, keys, significant figures or error values.
- `physics_phrases.py` on fi, en and fi-easy: 0 findings.
- Earlier Blocking item fixed: the fi-easy check in `jannitteesta` now states the condition "Samalla jännitteellä". The three languages agree.
- P = RI², P = U²/R and R = U²/P are derived from P = UI and U = RI. V²/W = Ω is right.
- Ranges are possible: P 0,0231–89,3 W, R 1,46–533 Ω.
- Hash 7ceb96ff39640c12 at the start and the end.
