VERDICT: PASS
CONTENT-HASH: 21409b5f4eeecaee

## Blocking
None.

## Polish
- sim-spec.md:1 — says the triangle under the current point is light orange ("vaalean oranssi"); sim.js draws it light green (EPL), like the lesson's figure `pinta-ala` — change the word to green.
- inquiry.json `exp-3` solution, Järkevyys — "Jousen C piste on kuvaajassa korkeimmalla", but the graph shows only the chosen spring's points, so A, B and C are never seen together — say that the points of C lie higher than those of A and B when the spring is changed.

## Checked
- Recomputed in one script with own formulas: 21 values of the text, inquiry, mistakes and exit ticket (k = 392.4 N/m, E_p = 0.1766 J, siirto 3.354 m/s, check-2 +10 N, check-3 0.15 m); all agree with lesson-answers.py.
- `mittaus`: least-squares slope through the origin 29.95 N/m; read value 30 N/m; no listed mistake falls inside a tolerance.
- Figure `kulmakerroin`: points and line read back from the coordinates, slope 40 N/m; `pinta-ala`: the area at 2x is four times that at x.
- Conditions: F = −kx with the origin at rest length, no overstretching; the hanging spring's restoring force is the sum of spring force and weight, said in the text.
- Force diagrams: `esimerkki`, `pari`, `malli-laatikko` right in objects, directions and lengths; in `virhe` F₂ is the only error.
- Simulation run in the preview in five states (B −0.10 and 0.05 m, C ±0.20 m, A 0.10 m): F, F_k, F_v and E_p match the model, arrows point the right way at one scale (6 px/N), the triangle is drawn on both sides.
- Experiments: locks isolate x (exp-1, exp-2) and the spring (exp-3); simState gives every measured key; feedback numbers equal the model values.
- Options: exactly one correct in each choice task; every distractor is wrong and its feedback right.
- Not judged: the exercise set; kalvot.json (not in the packet).
