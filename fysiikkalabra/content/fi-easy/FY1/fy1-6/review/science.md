VERDICT: PASS
CONTENT-HASH: 41c3567558316fb3

## Blocking

## Polish
- inquiry.json:simulaatio calc — "rajanopeutta eli suurinta nopeutta, jota ilmanvastus ei enää salli kasvaa" reads awkwardly (a speed that is not "allowed to grow") — e.g. "nopeutta, jota suuremmaksi nopeus ei ilmassa kasva".
- lesson.md:142 and summary — "ilmanvastus hidastaa … sitä enemmän, mitä pienempi massa on" is right as the effect on the motion (same drag, smaller mass); fine at FY1 (C). If space allows, "sama ilmanvastus hidastaa kevyttä enemmän" would make the mechanism clearer without forces.

## Checked
- Recomputed in one script: example 14,715 m/s → 15 m/s, 52,97 km/h → 53 km/h (converted from unrounded); exp-1 Δv/Δt = 9,81; data fit through origin 9,78 (line read 9,8; deviations ≤ 0,043 m/s, matching "noin 0,04"); siirto 11,1 → 11 m/s (mistakes 29,4/22,2/3,7); check-2 3,058 s (mistakes 11,0/30/0,327); exit 4,86 → 4,9 m/s, 29 m/s, ratio 6,06; retrieval 1,08 → 1,1 m/s (mistakes 1,82/2,7/0,93). lesson-answers.py output agrees.
- Retrieval data physically consistent: 1,4 m on the Moon from rest takes √(2·1,4/1,62) = 1,31 s.
- Figures to scale: free-fall positions 4,9/19,6/44,1 m and intervals 4,9/14,7/24,5 m on the 8,6 px/m ruler; same-fall t=1/t=2 offsets ratio 4,0; (t,v) graph points at 9,81/19,6/29,4/39,2 m/s within 0,5 px; data plot points and fitted line (slope 9,81).
- Simulation: vacuum v = gt for every mass; air model dv/dt = g − (K/m)v² with exact tanh solution; K, vt and fallen distance correct; 4 s vacuum fall 78,5 m fits the 0–80 m scale; dashed line v = gt; v:t defined only for t > 0.
- exp-3 model-answer numbers reproduced: 0,1 kg 10,5 m/s, 10 kg 37,5 m/s, 1 kg 27,5 m/s (matches capture).
- Experiments: exp-1 locks air and masses, varies t (slider step 0,5 s reaches 1, 2, 3 s); exp-2/exp-3 lock air, t, mA and vary mB (step 0,1 kg reaches the suggested masses); simState gives vA, vB; ilma values "0"/"1" match the select.
- Predictions, exp-2/exp-3 questions, virhe, check-1, check-c2: exactly one correct option each; distractor feedback names the real reason.
- Conditions stated: v = gt only without air resistance and from rest; Δv = gΔt for any interval at constant acceleration; mass independence only in vacuum.
- Model values called model values (exp-2 feedback, conclusion model answer), data marked simulated.
- Scope: v = gt as a linear model, no forces or s = ½gt² taught; within FY1.
