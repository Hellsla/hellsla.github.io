VERDICT: PASS
CONTENT-HASH: 822e59bf480629a5

## Blocking

## Polish
- assets/sims/fy5/fy5-5/sim.js:1031 — in the 1280 px capture the force scale label "50 µN" touches the right edge of the canvas and its unit is partly cut off. Fix: move xr from 590 a few px left (e.g. 584).
- inquiry.json (siirto, mistake 6378): the feedback reasons with "g ∝ 1/r²", but the task is about the force; "F ∝ 1/r²" fits (from earlier rounds).

## Checked
- sim.js diff against 0440f38: only graphics changed (backdrop, dust clouds, star glints, rock shading and craters, dark arrow rims, graph paper). model(), radius(), unit(), state(), record(), the arrow lengths and the simState keys are unchanged.
- The sim still implements F = γm₁m₂/r², F₁ = F₂, a = F/m, with spheres to scale (10 t → R = 37 px). The captures at 1280 and 390 px show equal force arrows and accelerations in the ratio 1 : 5, matching the readout of 83,4 µN, 8,34 and 41,7 nm/s². The decoration hides no arrow or label and suggests no extra force.
- One script recomputed every lesson and inquiry number with my own formulas: 0,28 µN, 686 N, 1,96 N, 3·10⁻²⁵ m/s², the g table, 8,93 and 4430 m/s², 1,99·10²⁰ N (estimate 1,8·10²⁰ N), the koe-1 and koe-2 values (83,4; 250; 41,7; 8,34; 1670…66,7 µN; Fr² = 6674; ratio 4,0), 2,724 vs 2,70 mm/s², 2642 km, 9,0 N, 130 N, 6,7·10⁻¹¹ N, 0,30 mm. All agree.
- The kuvaaja figure's points are to scale, as its label says.
- Each prediction has exactly one correct option, and every distractor's feedback is right.
- koe-1 and koe-2 lock everything except the parameter they vary, and simState gives the measured keys at those values.
- The model box, the calc box, the Johtopäätös model answer and the exit ticket agree with the theory and the scope (γ, no ω).
- The hash was the same at the start and at the end.
