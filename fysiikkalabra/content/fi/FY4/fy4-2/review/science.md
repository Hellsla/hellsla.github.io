VERDICT: PASS
CONTENT-HASH: a6c212f5c4f51999

## Blocking

## Polish
- lesson.md:5 — the aria-label says the stone's velocity arrow grows equally each time, but in the picture the arrows measure about 42, 52, 74 and 110 px (steps 10, 22, 36) instead of 1 : 2 : 3 : 4 — correct the arrows, or drop the claim from the label. Not blocking: the label says the scale is not exact, and the 1 : 3 : 5 : 7 gaps are right.
- inquiry.json:323 — the data task fits s = At² + Bt + C, while the theory now fits x = At² + Bt + C — say once that the fall distance s is here the position measured from the start of the scale.

## Checked
- New derivation in the worked example: A = ½a, B = v₀, C = −Δx gives (−v₀ ± √(v₀² + 2aΔx))/a; with a > 0 and Δx > 0 the minus root is negative (−25,4 s), so choosing plus is justified.
- Polynomial now in x: matches x = x₀ + v₀t + ½at², a = 2A, B = v₀, C = x₀.
- Example recomputed: 9,44 s and 8,72 m/s.
- Free-fall fit recomputed: A = 4,884, B = 0,126, C = 0,0013, g = 9,77 m/s².
- Experiments: 1 : 3 : 5 m; v = 2, 0, −2 m/s and x = 9 m at the turn; tangent ends (1,8 s; 1,8 m) and (4,2 s; 16,2 m) match the simulation's ±1,2 s tangent.
- Transfer 1,875 m/s², scooter 32 m, error task 24 m, stone 4,9 m and 14,7 m.
- Free-fall claims state that air resistance is small; one correct option in each choice, feedback right.
- Strobe picture measured: gaps 1 : 3 : 5 and 5 : 3 : 1, velocity arrows 1 : 2 : 3, constant acceleration arrow also at v = 0.
- Simulation code implements v = v₀ + at, x = v₀t + ½at²; v₀ and a are locked in every experiment.
- No screenshots were in the packet; the simulation was judged from its code.
