VERDICT: PASS
CONTENT-HASH: c1a734a08c7e883c

## Blocking

## Polish
- exercises.json:341 (fy3-14-L3-04) — the lower tolerance does not change the marking: templates/virhe.js judgeNumber accepts max(2 %, tolerance), so 331 (part a, measurement 1) is still "ok" for the part c) answer 335 (run with flJudge at 0.02 and at 0.005: the same result). Fix: let the box ask for a quantity that separates the parts, for example how much the correction changes the result of measurement 2 (37.8 kJ/kg), or accept the overlap and restore 0.02.

## Checked
- L3-04 recomputed: a) 331.0 and 372.9 kJ/kg, c) 335.1 kJ/kg; answers.py and the solution agree.
- The uncorrected value of measurement 2, 373 kJ/kg, which is the mistake the task is about, is rejected.
- Tolerance 0.005 is 333.3–336.7 kJ/kg: it fits three significant figures and would accept c_water = 4180–4200 J/(kg K) with c_ice = 2100 J/(kg K).
- 331 is also a sound measured value of the same constant, so the overlap teaches no wrong physics: not blocking.
- Only the tolerance changed. The hash was the same at the start and the end.
