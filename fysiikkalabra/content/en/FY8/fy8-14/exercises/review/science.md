VERDICT: PASS
CONTENT-HASH: 076c530cefa3994b

## Blocking

## Polish
- lessons/FY8/fy8-14/answers.py:3 — the docstring says "Data as in lesson-answers.py", but lesson-answers.py:10 and :80 still use Am-241 432.2 a, while the set uses 433 a — use 433 a there too (no answer changes).
- exercises.json fy8-14-L2-08 — tolerance 0.06 rejects 1.8 cm, which comes from a bone half-value layer read as 1.2 cm, within the stated 0.1 cm reading accuracy — widen it to about 0.11 (carried over).
- exercises/solutions.md:504 (L2-09) — three significant figures from a half-life read to about ±5 min — give 330 min ± 15 min (carried over).

## Checked
- The delta is one docstring line, 432.2 a → 433 a. It now matches the code (line 15), the task text and the solution of L1-05.
- L1-05: 100/433 = 0.23095, factor 0.85208, A = 31.53 kBq → 32 kBq.
- All 20 numeric answers recomputed with own formulas: they agree with answers.py, and answers and tolerances are the same as in the Finnish set.
- No 432 a is left in the task texts or solutions.
- Hash the same at the start and the end.
