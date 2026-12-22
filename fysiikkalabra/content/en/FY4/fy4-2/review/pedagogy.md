VERDICT: PASS
CONTENT-HASH: a52fb290348bd74c

## Blocking
(none)

## Polish
- assets/sims/fy4/fy4-2/sim.js (arrow drawing) — in the v0 = -4, a = 3, t = 6 s state (390 and 1280 px, before and after pictures) the blue velocity arrow reaches the canvas edge and looks cut, though the howto says the longest arrow is always visible — shorten the velocity arrow scale a little so the head fits. It was like this before the change too.
- sim at t = 0 (all widths) — the 0 labels of the x and v axes sit under the position and velocity markers and are hard to read — nudge the label or draw the marker over a gap.
- Sim box (fy4-2-sim-390.png) — a closed box "Assumptions of the model and explanation" appears above the three boxes How to use, Assumptions, How the calculation works, which looks like a duplicate; it is shared page code, not this change — for the shared-components queue.

## Checked
- Read the whole packet: slot goals, glossary, lesson.md (key idea, formula, staged worked example, misconception, summary), all of inquiry.json (hook, retrieval, both predictions, sim text and boxes, experiments 1-3 with questions, hints, mistakes and solutions, conclusion, fall-fit interpret, reflect, error spotting, transfer, three checks) and the exit ticket.
- Learning path: the stone question is answered by exp-1/exp-2 and check-3; predictions are refutable by the tables; the quadratic fit covers the slot's skills; the workload is one lesson. Texts are unchanged by this round, so these judgements stand from the earlier PASS.
- Looked at fy4-2-ennen-jalkeen.png (360, 390 and 1280 px; 4-5 states each), fy4-2-en-390.png, the 390 px sim capture and the 1280 px lab capture.
- The new drawing teaches better than the old: the sky, road and hills are calm; the strobe carts, the blue v arrow, the orange a arrow and the dashed tangent keep their meaning, and each arrow has a label, so colour is never alone. The darker area below the time axis and the highlighted marker are clearer than before; nothing was lost or hidden at 360 px.
- The experiment states (v0 = 0, a = 2; v0 = 6, a = -2 at t = 5 s) show the turning round and the tangent clearly and can still refute predictions 1 and 2.
- English page: the decimal point is consistent in readout, sliders and tables (2.0 m/s², 11.3 m); the labels are LaTeX and nothing is clipped at 390 px.
- Did not open the exercise captures (the exercise set is reviewed apart); the hash matched at start and end.
