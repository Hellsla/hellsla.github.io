VERDICT: PASS
CONTENT-HASH: 29b54eace4007329

## Blocking

## Polish
- assets/sims/fy4/fy4-14/sim.js:1146 — before *Käynnistä*, a = g is shown in the readout, but the orange arrow is hidden (t > 0). The behaviour has not changed and the view is still correct, but the arrow could show the initial a = g at t = 0 too — optional.

## Checked
- Diff from origin/main: only drawing code in sim.js changed (sky gradient, two cloud layers, gradient shading, canopy, white-edged open-headed v/a arrows, glow and ring on the graph, axis heads). drag(), state(), advance(), DT, TEND, the sampling and the simState keys are unchanged, and so is the vArrow length/clamp logic.
- Clouds move up as y grows (the far layer at 0,2 px/m, the near one at 0,5 px/m): the relative motion is correct and gives no false picture of rising. The ring and halo sit at (t, v) on the line.
- I recomputed everything in one script with my own Euler run of F_v = kv² and checked it against √(mg/k): vT 47,6 / 54,9 / 61,4 m/s, head down 88,6, under the canopy 5,11 m/s, FvMax 3,92 kN = 5,0 G, G 589 / 785 / 981 N. These match pred-1/2/3, exp-2, johtopäätös and the model box (3,0 s opening).
- The vt figure was read off the pixels: 5 s → 36,8 / 40,7, 10 s → 46,1 / 56,6, plateaus 47,6 / 61,5 m/s, dashed slope 9,8 m/s². It is to scale.
- Hook: 200 km/h = 55,6 m/s (model value 54,9) and < 20 km/h (5,1 m/s = 18,4 km/h): consistent.
- Worked example: a = (mg − F_v)/m = −18,4 m/s², upward. Solved symbolically first; 3 s.f. justified; the Järkevyys check (F_v ≈ 2,9 G) is a real check. The figure's arrow ratio is 144/50 ≈ 2,9.
- siirto: mg sin α − F_μ = 303,9 N. The mistakes 367,9 / 573,2 / 671,8 / 735,8 N are all distinct, and the N 637,2 in the diagram data equals mg cos α. check-2: 627,8 N, mistake m·v = 352.
- Force diagrams (pudotus, ylos, varjo, esimerkki, valitse a–d, check figures, check-3 model): object, directions, F_v against v relative to still air, ΣF apart and green, v/a not drawn as forces, no third-law pairs. Each distractor has one error and its feedback names it.
- Assessment: exactly one correct option in kertaus, pred-1–3, exp-1/2 questions, valitse and check-1. Each experiment locks the other two parameters and simState gives G, vT, Fv and FvMax at those values (FvMax only when done).
- Conditions stated: still air, constant density (pred-1 peak feedback), no buoyancy, "samankokoiset ja samanmuotoiset" for the mass claim. The theory, summary and exit ticket are consistent with each other. Screenshots seen: sim-1280, exp-2-390-1.
