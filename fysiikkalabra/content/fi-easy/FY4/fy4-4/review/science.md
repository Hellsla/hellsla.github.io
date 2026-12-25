VERDICT: PASS
CONTENT-HASH: 0adfa18cabb36b11

## Blocking

## Polish
- content/fi-easy/FY4/fy4-4/inquiry.json:131 — the `howto` box explains the speed "*Normaali*", but the simulation's menu shows "tavallinen" (hidas · tavallinen · nopea) — use the same word in both.
- content/fi-easy/FY4/fy4-4/inquiry.json:131 — `howto` and `calc` call a_x "kulmakerroin", while the simulation's readout says "kuvaajan suoran jyrkkyys"; a steepness of −2,00 m/s² also reads oddly — use "kulmakerroin" in the readout, or explain the word once in `howto`.
- content/fi-easy/FY4/fy4-4/inquiry.json:3 — `contribution` (not shown on the page) says "kärryn mittauksista", but the numbers are model values — "simulaation mallin arvoista".

## Checked
- Recomputed with my own script: example (4708,8 N; 491,2 N; 1,02 m/s²; wrong way 10,8), siirto (7000 N; mistakes 25 200, 5,0, 13 734), check-2 (1,0; mistakes 1,667, 2,333), check-3 (11,8 N; 1,67 m/s²), exit ticket (4 times). All agree; the rounding reasons are right.
- Simulation run in the built fi-easy page at 8 settings (experiments 1–3, 1,5 kg, 3 N on 0,50 kg to the left, F = 0): fitted a_x = ΣF_x/m, and the final v_x = v0 + at each time.
- Experiment 3, pull to the left: v_x goes 1,5 → −0,50 m/s through zero at 0,75 s with one slope −2,00 m/s², as the feedback of prediction 3 says.
- Experiments: each locks everything except its varied parameter, and `simState` gives the measured keys; missing friction and air resistance, and the constant pull, are stated in the model box.
- Predictions, recall, the experiment 3 question, valitse and check-1: exactly one right option each; the feedback's physics and numbers are right.
- Figures opened: kokonaisvoima (friction a third of T, ΣF apart), nosturi (four cases; a down when the rise slows), esimerkki (T slightly over G), kuvaaja (points on F/0,50 kg and F/1,0 kg).
- Valitse a–d opened: a has T > G; b, c and d each carry only the intended error (T = G; T < G; an invented F downwards).
- Solution diagrams of siirto, check-2 and malli-kirja opened: right forces, directions and proportions; no forward force on the braking car; the different scales in check-2 are stated.
- Truck explanation: equal driving force is stated, the load's rolling resistance is mentioned, and mass is named as the main reason.
- Scope: laws of motion on a line only; hash the same at the start and the end.
