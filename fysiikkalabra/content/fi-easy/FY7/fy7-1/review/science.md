VERDICT: PASS
CONTENT-HASH: 7e60d7966acb8376

## Blocking

## Polish
- lessons/FY7/fy7-1/lesson-answers.py:856 — the comment lists θ(24 cm) = 6,2°, but the script itself gives 6,6°. No text the student reads uses this value. — Change the comment to 6,6°.

## Checked
- sim.js diff against origin/main: only the drawing changed (wood texture, gradients and shadows on the magnet and compass, the up-arrows, the needle shading). H = 400 replaces p.height in the drawing only. magnetField, model, A, C, BH, the needle dynamics, the adapter, the controls and window.simState are unchanged.
- Before and after captures (Earth off at φ = 90°; N pole west with the grid; start state): the N half of the needle is red and points along the total field. At φ = 90° with Earth off it points west, θ = −90°. The arrowheads on the field lines point away from N, the grid needles agree with the field, and Earth's field B_h points north. Nothing in the new graphics misleads.
- I recomputed every number in one script with my own pole-model formulas: exp-1 B_m 30,0 / 15,5 / 9,15 / 2,87 µT and θ 65,0 / 47,9 / 33,2 / 11,6°; the ratio 10,45 (answer 10,4 ± 4 %, so the readout ratio 10,3 is accepted); exp-2 θ 90 / 13,3 / −90 / 166,7 / 90°. All agree with lesson-answers.py.
- Kaava: B_h = 14,3 µT and B_v = 50,0 µT (52 µT, 74°). The pysähdy sum 50 µT. Figure vector-sum 24,4 µT at 55°. Example B_m = 14 tan 52° = 17,9 µT, rounded to 18 µT (two significant figures, justified). Its check, B_h/cos 52° = 22,7 µT, is right.
- virhe: 22,8 µT and 52,1°, exactly one correct option. siirto: 37,6°, with the mistakes 55,0°, 59,0° and 52,4° each matched to its error. Exit ticket: 5000 µT, about 96. kertaus: 500 m.
- pred-1 and pred-2: each has exactly one correct option, and every distractor's feedback gives the right reason (single pole goes as 1/d², the dipole's poles cancel, like poles repel).
- Experiments: each locks the other parameters and varies only r or φ. The simState keys Bm and theta exist.
- check-1 (Earth's S pole of the bar-magnet model sits near the geographic north pole) and the naming note agree with the theory and the summary. check-2: the figure shows like poles with no arrows, which matches the key.
- Ferromagnetism and domains, the Curie temperature 770 °C, and no para- or diamagnetism, as the scope note requires.
- The sim's boxes (model, calc) state the pole model, the 14 µT Earth value, that the compass does not disturb the field, and the damping.
