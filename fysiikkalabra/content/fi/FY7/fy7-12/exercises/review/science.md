VERDICT: PASS
CONTENT-HASH: 3e2cc67af739ed6e

## Blocking
None.

## Polish
- exercises.json (L3-04) — 17.4 is now refused ("close" message), but the task never says that a maximum is rounded down — "Anna vastauskenttään kohdan a) tulos." → "Anna vastauskenttään kohdan a) tulos. Pyöristä suurin arvo alaspäin."
- solutions.md (L2-03) — the formula step ends in v = c sin α_r : n₂, but the substitution goes through n (carried over).
- solutions.md (L3-05, answer) — 16.1 mm has three figures, though n₁ − n₂ = 0.09 limits the accuracy (carried over).

## Checked
- L2-01 recomputed: 1.47 sin 75.0° = 1.4199 → 1.42; mistake 0.3805 = 1.47 cos 75.0°. The core's own 1.47 and the inverted 1.52 are outside the tolerance.
- L3-02: (1.480 · 1000 m : c)(1.480/1.420 − 1) = 208.45 ns → 2.1 · 10² ns; the path is 4.2 % longer; mistake 5142 ns is the whole zigzag time. The shortcut L(n₁ − n₂)/c = 200 ns is outside the tolerance.
- L3-04: θ_max = 17.367° (A 14.03°, C 9.82°). Rounding a maximum down to 17.3° follows the guardrails, and the stated reason is right. The key 17.04 with 2 % accepts 16.70–17.38°: 17.3 and 17.37 pass, 17.4 does not.
- L3-05: R_min = 0.50 · 2.89/0.09 = 16.06 mm; mistake 32.11 mm uses the diameter as a.
- New figure kuitu drawn and looked at: OT = R − a perpendicular to the ray, OP = R + a, α between the ray and PO, reflected ray by the law of reflection and inside the core. It agrees with sin α = (R − a) : (R + a), says that it is not to scale, and stands only in the solution.
- Answers, tolerances, mistake values and the numbers of the solutions are the same in fi, en and fi-easy (compared by script).
- Delta review of the diff and the solutions it touches. Hash 3e2cc67af739ed6e at the start and the end.
