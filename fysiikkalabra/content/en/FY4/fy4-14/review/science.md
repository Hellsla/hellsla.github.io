VERDICT: FAIL
CONTENT-HASH: f8e07d497e6c00fb

## Blocking
- assets/sims/fy4/fy4-14/sim.js:188-189 — A (internal consistency) — the air resistance arrow's label is written in the code as F_v, so the English simulation's force diagram shows F_v while its own readout, the model box, the experiment tables and the whole chapter say F_d; F_v is defined nowhere on the English page (seen in the browser before and after the parachute opens) — take the label from the language strings, as fy4-17's sim.js does with `__('F_vastus')`: add the key to `sims.fy4-14` in every language (F_d in English, F_v in Finnish).

## Polish
- lesson.md, first stop-and-think box — "leaves the plane at rest relative to the air" is said without its condition; the plane moves through the air — add "(the speed of the plane is ignored)", as the theory below does.

## Checked
- Recomputed with my own integration: terminal speeds 47.6, 54.9 and 61.4 m/s belly down, 88.6 m/s head first (80 kg), 5.1 m/s under the parachute; all agree.
- Greatest air resistance (80 kg) 3.9 kN, 5.0 times G; at most 5.3 times belly down and 9.0 times head first, as the text says.
- Worked example -18.4 m/s², F_d/G = 2.88; siirto 303.9 N; check-2 627.8 N; mistake values 573, 672, 736 and 352 fit their feedback.
- Simulation run in the browser (60 kg closed, 80 kg opened): the readings equal my values, v stays positive, F_d = G at the end.
- Experiments isolate the varied parameter, and simState gives the measured keys after the run.
- Figures seen: three stages, rising and falling ball, parachute; directions right, lengths to scale, F_d everywhere.
- Option figures of the volleyball task and check-1: one correct, one error in each wrong one, feedback right.
- Force diagrams in the solutions show F_d; equations and signs follow from them.
- Conditions stated: still air, constant density, buoyancy neglected; F_d = kv² stays in the model box, inside FY4 scope.
- Hash the same at the start and the end.
