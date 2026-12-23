VERDICT: FAIL
CONTENT-HASH: 3be49da97b979642

## Blocking
- content/fi-easy/FY4/fy4-4/exercises/solutions.md:187 (L1-07) — **A**: "kaksi merkitsevää numeroa, koska massassa $170\,\text{g}$ on kaksi merkitsevää numeroa". By the guardrails a value's trailing zeros are significant unless the task says otherwise (230 V has three), and the lesson's worked example counts $480\,\text{kg}$ as three. So $170\,\text{g}$ and $400\,\text{m/s}^2$ both have three — fix: lines 185–187 $0{,}170\,\text{kg}$, answer $68{,}0\,\text{N}$, "kolme merkitsevää numeroa, koska massassa $170\,\text{g}$ ja kiihtyvyydessä $400\,\text{m/s}^2$ on kolme numeroa". exercises.json needs no change (68, 2 %). The Finnish (line 187) and English (line 193) solutions say the same.

## Polish
- content/fi-easy/FY4/fy4-4/exercises/exercises.json, L2-10, last reason's feedback (carried over) — the weight is 26.5 times the force, "noin 26" — "noin 27" or "yli 26".

## Checked
- The packet's diff is empty (same hash as my earlier PASS), so I read the whole set again; the blocking item is old text that the earlier report missed.
- All 22 numeric answers recomputed from the task texts with my own script: all agree with exercises.json and answers.py within tolerance.
- Data tasks by least squares: L2-05 m = 0.498 kg, L2-06 F = 1.21 N, L3-04 m = 2.00 kg and friction 1.19 N; the solutions' values agree.
- Choice tasks L1-06, L2-08, L2-10: one right option each, feedback numbers right.
- Mistake values of L1-10 and L2-09 come from the errors their feedback names.
- Force diagrams of the solutions opened: forces, directions and proportions agree with the motion.
- Figure kuvaaja-ab: points on 0.50 kg and 1.0 kg lines; masses not given away.
- L1-09: the Moon's 1.622 m/s² taken from the solution, not checked in MAFY.
- Hash the same at the start and the end.
