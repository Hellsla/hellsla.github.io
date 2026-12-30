VERDICT: PASS
CONTENT-HASH: d869a549628a1423

## Blocking

## Polish
- lessons/FY5/fy5-8/sim-spec.md:1 — says the triangle is "vaalean oranssi"; sim.js draws it light green, like figure `pinta-ala` (same finding as in the Finnish review) — write "vaaleanvihreä".
- inquiry.json:277 — exp-3 solution says "Jousen C piste on kuvaajassa korkeimmalla", but the graph shows only the chosen spring's points, never A, B and C together (also in the Finnish) — say that C's point lies higher than those of A and B did when the spring is changed.

## Checked
- Every changed sentence of lesson.md read against the Finnish: same laws, conditions (no overstretching; origin at rest length; hanging spring = spring force + weight) and causes. Added explanations (rest length, slope) are right.
- Script comparison: no number, formula or unit in lesson.md, inquiry.json or exit-ticket.json differs from the Finnish.
- Recomputed with own formulas: k = 392,4 N/m, E_p = 0,1766 J; line 40 N/m; measured spring 29,95 N/m (key 30 ± 7 %); siirto 3,354 m/s; check-2 +10 N; check-3 0,15 m and 59 N; exit 1,0 J; every mistake value.
- Force diagrams: drawings identical to the Finnish ones; `esimerkki`, `pari` and `suunta` right; in `virhe` only F₂ is wrong.
- Simulation code read: F = −kx, F_k = F_v = kx, E_p = ½kx² with k = 20, 50, 80 N/m; arrows 6 px/N; limits said in the model box. Not run here (no build); one capture of the Finnish page seen.
- Experiments lock everything but the varied parameter; simState has every measured key; feedback numbers match.
- Same single correct option as the Finnish in all choice tasks; feedback right.
- Exercise set not judged.
