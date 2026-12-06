VERDICT: PASS
CONTENT-HASH: 114f11a0f3dbea48
Translation review, round 1 (en): the new task fy9-harjoituskoe-s11 and the changed counts in unit.md, unit.json and teacher.md, compared against the Finnish original (PASS e566f8d01939bc1e).

## Blocking
- (none)

## Polish
- s11 c: the `equation` criterion detail writes the wire's cross-section as $A_\text{w}$, but solutions.md (Given, Formula, Conversions) and the Finnish use $A_\text{l}$. The physics is the same; one symbol in both places would be clearer.
- s11 d model answer: the same point as in the Finnish report. "If the ring's own field kept the total flux constant, the cause of the current would disappear" holds because the ring has resistance. Naming that in one clause would stop students carrying it over to a superconducting ring (C).

## Checked
- I recomputed everything in my own script. $A = 3.14\cdot10^{-4}$ m², $B_0 = 18.998$ mT ≈ 19 mT (tasks.json 19.0, answers.py 18.998). $R = 1.665$ mΩ, $e_0' = 1.875$ mV, $e_\text{eff} = 1.326$ mV, $P = 1.056$ mW (tasks.json 1.06 ± 6 %). $I_\text{eff} = 0.80$ A. With $R = 1.7$ mΩ, $P = 1.03$ mW (accepted). The peak-voltage mistake gives 2.11 mW ("twice as large"). $B_0$ is 380 times the Earth's field, so "about 400" is right.
- Task text: $N = 400$, $d = 2.0$ cm, $f = 50$ Hz, $e_0 = 0.75$ V, $1.0$ mm², $\rho = 2.65\cdot10^{-8}$ Ω·m, horizontal planes, vertical field, own field neglected. Same as fi.
- b: $T = 20$ ms, $e = -NA\,\Delta B/\Delta t = -0.75\,\text{V}\cdot\cos(2\pi ft)$, the quarter-period (5 ms) shift, negative while B grows, sign freedom allowed. The figure's en alt text matches the shared figure (−0.75 V at t = 0, zeros at 5/15/25/35 ms).
- d: Lenz, the induced field points down inside the ring, the current is clockwise seen from above, it reverses when B falls, and the energy comes from the coil's supply. The "opposes the field, not the change" mistake line is correct. All agree with fi.
- Rubric: a 3, b 4, c 4, d 4, so 15 p. The criterion points and the answers/tolerances are identical to fi. Skills are fy7-5, fy7-6, fy7-7 and fy6-6. The source note says the numbers are not a measurement.
- Counts: unit.md, unit.json and teacher.md say 12 problems, answer seven, Part II 4 of 8, 20 + 60 + 40 = 120 p, as in fi. practice.py check gives 11 tasks and 180 p in fi, en and fi-easy.
- The unit hash is the same at the start and the end.
