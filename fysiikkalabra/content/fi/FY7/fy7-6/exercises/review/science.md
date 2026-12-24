VERDICT: PASS
CONTENT-HASH: 133cf60014ded8b5

## Blocking

## Polish

## Checked
- Delta review: only the diff and what it touches were judged. Hash identical at the start and the end.
- L2-04: the claim that the braking force also falls is gone. "The power falls as the speed falls: P = Fv" holds for an eddy-current brake below and above its critical speed. The answer 4.17 MW is right (hundreds of heaters of 6-10 kW).
- L2-02, value 0.001: 0.015 V / 15 ohm = 0.001 A, so "you used the voltage of one turn only" now names the right error.
- All 11 `mistakes` values in 9 tasks recomputed in one script from the task text: each is the result of the error its feedback names, and none is within the tolerance of the right answer. The 9 answers agree within 1.5 %.
- L2-07: the time falls to a quarter (0.40 s to 0.10 s), the voltage grows 3.8-fold; products 0.102-0.108 Wb, flux change 0.349 mWb.
- L3-05: at the same volume, resistivity and alternating field, P is proportional to E^2 and E to d, so P is proportional to d^2; the task states the conditions. k = 1.201 W/mm^2, P = 0.147 W, ratio 8.2.
- The Blocking item of the previous report (L2-04) is corrected.
- `lessons/FY7/fy7-6/answers.py` runs with its asserts passing.
