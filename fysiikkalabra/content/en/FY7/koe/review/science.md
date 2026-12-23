VERDICT: PASS
CONTENT-HASH: efe910d05cfccbb2

## Blocking
None.

## Polish
- k6, task text: loss is proportional to P², so "energy that corresponds to 4000 h at 12 MW" gives E = P_h t only if the farm runs at 12 MW for those 4000 h (B, minor: part d names constant power as an assumption of the model).
- k7 c, new accepted alternative: "of the size of" should be "at most", since a smaller deviation leads to the same conclusion; the ticks it earns are not named.
- k5 b, rubric conclusion: the detail adds the comparison of orders 2 and 3, which the task does not ask for; mark it as an extra.
- k2 d, Principle: the condition v ⊥ B is attached to the wrong claim. The force is always perpendicular to both; v ⊥ B makes the path a circle (carried over).
- k2 a: the task writes Δ(r²) ≈ 2rΔr, the model answer "=" (carried over).

## Checked
- Scope: delta, the diff of tasks.json and solutions.md since 9aeae7cdca.
- k2 c: extreme lines recomputed, 1.681 and 1.849·10¹¹ C/kg, half the difference 0.084, so 0.08·10¹¹ C/kg; the unrounded values now give the stated result. 1.74 is the least-squares value used in part c.
- k5 b: d = 3.327, 3.347, 3.321 µm, ±27, 12, 6 nm (0.8, 0.4, 0.2 %), spread 0.8 %. Orders 2 and 3 differ by 26 nm against 18 nm; "other errors too" is justified, and rubric and solution now agree.
- k6: "ideal" is the condition N and I need: 500 turns, 600 A. Losses 1.728 MW and 57.1 kW, saving 334 200 €, payback 8.98 a.
- k7 a: Wien's law is linear through the origin in 1/T, as the rubric asks.
- k7 c: tolerance 0.4 is relative, 2.9–6.7 %. b = 2.76 gives 4.8 %, b = 2.75 read from the graph 5.1 %. All five products λT (2.73–2.78·10⁻³ m·K) lie below 2.898·10⁻³.
- The English set says the same physics as the Finnish one in every changed line; the numbers of tasks.json agree field by field (script).
- practice.py check run: no errors. Hash efe910d05cfccbb2 at the start and the end.
