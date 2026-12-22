VERDICT: PASS
CONTENT-HASH: 7884c2a5adb399ae

## Blocking

## Polish
- inquiry.json check-2 solution, Reasonableness — "although the speed is a tenth of it": the model gives a terminal velocity of about 49 m/s for 64 kg belly down, so 5.5 m/s is about a ninth — "about a tenth" would be more exact.

## Checked
- The sim.js diff against origin/main is drawing only: sky gradient, two cloud layers, gradient shading on the suit, rig, skin and canopy, white-edged v/a arrows, glow and ring on the graph. The model, simState, the force diagram, labels and decimal sign are unchanged.
- I ran the sim in Playwright on preview/en/fy4-14.html (80 kg, belly down, chute opened at 20 s). At t = 8.1 s v points down, a is a short arrow down, F_v < G. At t = 21.8 s the canopy is half open, v is short and down, a is long and up, F_v (cut arrow, drawn from the top face) > G. At the end vT = 5.11 m/s, FvMax = 3923 N, G = 785 N. The new drawing does not mislead.
- Own Euler run of F_v = kv²: Terminal velocities: 47.6, 54.9 and 61.4 m/s (match √(mg/k)), head first 88.6 m/s, under the canopy 5.11 m/s. FvMax is 3.92 kN, 5.0 × G.
- Figure vt checked against its pixel scale: free fall reaches 70 m/s at 7.1 s, the 100 kg curve is at 40.7 m/s at 5 s, and the plateaus are at 61.5 and 47.6 m/s.
- Worked example: mg = 833.85 N, a = −18.4 m/s², F_v/G = 2.88 ("almost three times"). Signs and the symbolic-first steps are correct.
- siirto: 303.9 N. The mistake values 367.9, 573.2, 671.8 and 735.8 N all match their feedback. check-2: 627.8 N; mistake m·v = 352.
- - Predictions 1–3 and the experiment questions each have exactly one correct option, and each distractor's feedback is right. Experiments 1–3 hold the other two parameters fixed, and simState has the keys G, vT, Fv and FvMax.
- Force diagrams checked against the checklist: pudotus, ylos, varjo, the example diagram, the valitse a–d options (one error each), the check-1 options and the check-3 model criteria.
- Theory, summary, exit ticket and model answers agree: F_v points against the velocity, F_v = G at terminal velocity, and the net force points up while the chute opens.
