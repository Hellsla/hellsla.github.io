VERDICT: PASS
CONTENT-HASH: 984d2533e07df3e8

## Blocking

## Polish
- inquiry.json johtopaatos model — "Lastatun kuorma-auton massa on moninkertainen" is fine, but "noin kaksi–kolme kertaa" would be a more concrete scale for a timber truck — optional.

## Checked
- Read the whole packet: course goals and scope, slot, glossary, check results, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails, force-diagram rules. Also read `git diff origin/main...HEAD -- sim.js`.
- The sim diff changes only drawing (situation, motion, diagram, arrow, graph, the new shade). model(), pos, vel, findEnd, fit, restart, simState, the adapter and the controls are unchanged (grep of the diff finds none of them). Force arrow lengths stay S·F (tip at L = |vec|·S), so the voimakuvio is still to one scale (11 px/N, 10 px/N on a phone). The v and a arrows keep their lengths.
- New wheel rotation rot = x·PX/5 with a 5 px wheel radius is rolling without slipping, clockwise when moving right. The mass blocks are still (m−0,50)/0,25. The 1280 and 390 px captures show G = N, the short F, two blocks at 1,0 kg and force, velocity and acceleration in red, blue and orange.
- One script recomputed: example mg = 4708,8 N, a = 1,02 m/s² (wrong 10,8). Experiments: a = 1,0/2,0, 2,0/1,0 and −2,0 m/s². siirto 7000 N, with mistakes 25 200, 5,0 and 13 734. check-2 1,0 (mistakes 1,67, 2,33). check-3 1,67 m/s², N ≈ 12 N. Exit ticket ×4. All agree with lesson-answers.py and the text.
- Run ends: exp-1 and exp-2 last 1,0 s (3 N on 1 kg reaches the end at 1,07 s). exp-3 to the left lasts 1,0 s with v_end = −0,5 m/s, so the reversal is visible. exp-3 to the right ends at 0,75 s, with enough samples for the fit. Measured keys sumFx, a, m, v exist in simState.
- Figure "kuvaaja" pixel positions match a = F/m for 0,50 and 1,0 kg. Example figure T:G = 1,102 against the true 1,104.
- Predictions: exactly one correct option each, and every distractor's feedback is right (the weight on a level track is cancelled by N; the acceleration points along the change in velocity). The exp-3 question is consistent.
- valitse: the correct option has T > G when slowing on the way down; b (equal), c (T < G) and d (extra F) each have one error, as their feedback says. Captures 6 and 9 checked.
- Theory: ΣF̄ = mā is a vector law, the net force points along the acceleration (crane, ball thrown up), N = kg·m/s². The model's simplifications (no friction or air resistance, constant pull) are stated in the sim box.
- Hash the same at the start and the end.
