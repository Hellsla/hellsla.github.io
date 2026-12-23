VERDICT: FAIL
CONTENT-HASH: 1e8e4c02fa330d49

## Blocking
- exercises/exercises.json:308 (L2-08, first reason's feedback) — B: "the same energy is needed to break the nucleus into parts" holds only for splitting into separate nucleons. The option's "parts" are the product nuclei: C-12 → 3 He-4 needs 7.3 MeV, not 92 MeV, and U-235 fission releases energy, as the next feedback says. Fix: "…to break the nucleus into separate nucleons." Same condition at exercises/solutions.md:538.
- exercises/solutions.md:432 (L1-08) — A: "three significant figures like the conversion factor", but 1.602 has four. Fix: "like the energy 200 MeV".
- exercises/solutions.md:143 (L2-01) and :341 (L3-01) — A: "two significant figures like the power 4300 MW" breaks the guardrail that a rated value's trailing zeros are significant (four here). L2-01's stored answer is 1.51 kg, its solution says 1.5 kg. Fix: 1.51 kg; L3-01 4.53 kg, three figures as in 200 MeV (also exercises.json).

## Polish
- exercises/solutions.md:627 (L2-09) — 160 MeV is of the order of hundreds of millions of electronvolts, not millions.
- exercises/exercises.json:434 (L3-06) — a fission product with a 5 h half-life has decayed long before the fuel reaches interim storage; say "a fresh sample" or drop the storage.
- Figure fy8-11/sidosenergia-luku — the description gives no readings, so L2-09 cannot be done without seeing it; add a few points other than A = 100 and 200.
- answers.py:30 — the comment says 8,95e37; the value is 8,94e37.

## Checked
- Read all exercise and solution text. The course rules, answers.py, figure code and guardrails are identical to the Finnish packet's by diff and were read there.
- The packet's exercise brief is empty in English; notation was judged against the Finnish brief.
- Hash the same at start and end.
- All 19 numeric answers recomputed from the task data with own formulas: all within tolerance; the English data equal the Finnish.
- L3-04 own least squares: 30.3 a and 249.7 a. L3-05: 1536 MW, 1029 MW, 543 kg, 1.54·10⁶ t.
- L2-08: 12 · (7.074 − 7.680) = −7.27 MeV.
- Choice tasks: exactly one correct option each; the mistake values match their feedback.
- Both graphs rendered from the Finnish generators, without LaTeX labels: the readings the tasks need can be made.
