VERDICT: PASS
CONTENT-HASH: 0bb3b01ca20f6cc5

## Blocking

## Polish
- solutions.md (fy3-13-L3-03, Model answer) — the example "an air leak" has no direction: gas leaking out while the flask is heated moves θ₀ below −273 °C, away from −262 °C. Fix: keep "an error of the pressure gauge" alone, or say when the leak happens.

## Checked
- L3-03: n = 11.15/6.00 = 1.858, so 1.86; the unit "times" agrees with the answer line "1.86 times".
- Ran flJudge with the new unit: 1.86, "1.86 times" and "1,86 kertaa" are accepted; 2 and the inverse 0.54 are rejected.
- The task asks for a count, so a dimensionless unit is right; answer, tolerance and answers.py are unchanged.
- The hash was the same at the start and the end.
