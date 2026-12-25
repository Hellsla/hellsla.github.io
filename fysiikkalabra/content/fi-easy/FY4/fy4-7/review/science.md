VERDICT: PASS
CONTENT-HASH: 8d3daeda1bfcd7bc

## Blocking

## Polish
- inquiry.json (check-3, `model`) — the model answer uses the rises 1,8 m and 0,46 m, but the edited phenomenon text no longer gives them (0,46 m comes from the retrieval task, 1,8 m is not computed anywhere on the page) — add "$h = \tfrac{v^2}{2g}$" before the numbers, or leave them out.

## Checked
- The lesson was edited during this review (hash cc6232ce53b718a1 → 8d3daeda1bfcd7bc). I compared the packet's lesson.md, inquiry.json, exit ticket and lesson-answers.py with the disk: only the phenomenon text differs (the two heights were removed). It was judged again: v → 2v gives 4h with small friction, correct.
- Every number of the text, options, feedback, mistakes and hints recomputed in one script; the ramp values by step-by-step integration: h = 0.051, 0.204, 0.459 m; with friction 0.378 m, 2.41 m/s, 2.91 J. All agree.
- Worked example: 4896 J + 16 677 J = 21 573 J → 22 kJ; symbols first, two figures justified, the estimate 23 kJ is a real check.
- Transfer 14.16 m (mistakes 183.5 and 28.32); graph task 0.50 kg from (4; 4), and (2; 1) and (6; 9) lie on the drawn curve.
- Simulation run in the browser for eight settings: h_max, v_paluu and E_mek match my values; without friction E_mek is constant on every frame, with friction it only falls. The largest case (16 J) fits the scale.
- Experiments: each varies one parameter and locks the others; the measured keys exist in simState with the stated values.
- Derivation of ½mv² from v²/(2g), also along the ramp (g sin α, distance v²/(2g sin α)), is right, and its conditions (no friction, g constant near the surface) are said.
- Conservative force, spring energy, friction → internal energy, and the condition for constant E_mek (no friction, no work by other forces) agree in theory, summary, feedback and checks.
- Figures: hero 3/4 h at v/2, ramp h : 4h and v : 2v, E_k graph points, zero-level figure (150 px per metre, 8.8/3.9/0 and 4.9/0/−3.9 J) are right.
- Each choice task has exactly one correct option, and the wrong options' feedback is right; the exit ticket's three answers are correct.
