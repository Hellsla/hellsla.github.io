VERDICT: PASS
CONTENT-HASH: 36ce3341337e515a

## Blocking
None.

## Polish
- solutions.md:258 (L2-07, not in the diff) — the check uses 10.4 m, just below the limit 10.42 m — use 10.42 m.
- solutions.md:395 (L2-11) — the solution now uses the limit √10 ≈ 3.2, while the task text and the correct option's feedback use 3. Same result (4.8); use one limit.

## Checked
- Delta review: every changed line with its whole task and solution, and answers.py.
- L2-08: "temperature change is three times as large" is right (30 K against 10 K); 0.48 mm and 0.72 mm, ratio 1.5; one correct option.
- L2-06: 1.10 mm / (0.800 m · 60 K) = 22.9 · 10⁻⁶ 1/K; two figures from ΔT = 60 K, answer 23. The 3 % tolerance accepts 22.9 and 23 and excludes steel and copper.
- L2-06 b): a least-squares line through all seven points gives 22.9 · 10⁻⁶ 1/K, so "the same slope as the end points" holds at this precision.
- L3-05: A = 0.2827 mm², h = 75.9 mm, without the bulb 77.8 mm (+2.5 %), water 12.9 mm; the finer area reproduces the written results.
- L2-11: 0.48 m gives 10⁰ m under either limit.
- answers.py: 21 numeric answers recomputed with my own formulas, no difference; only a comment changed.
- Captures not opened (text change). Hash the same at the start and the end.
