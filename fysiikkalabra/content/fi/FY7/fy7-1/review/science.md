VERDICT: PASS
CONTENT-HASH: 0e043c98e021d77a

## Blocking

## Polish

## Checked
- Simulation change (work queue 91): I read `git diff origin/main` of sim.js. Only drawing changed: wood grain and vignette, a pale edge under the field lines, shading on the magnet and compass, `upArrow`, shaded needle flanks, and `H = 400` in place of `p.height` in the table and the grid loop. `magnetField`, `model`, the constants A, C, BH, O and PX, the needle dynamics, the adapter and `window.simState` are unchanged.
- In the after captures (maa pois, φ = 90°; N pole west with the grid) the needle's N end is still the red arrow-shaped half. At φ = 90° with Earth off the needle points west (θ = −90°), and the grid needles follow the pole-model field. The shading does not change which end reads as N or which pole is red or blue.
- I recomputed every lesson and inquiry number in one script with my own pole model (k/d² per pole, scaled to 30,0 µT at 10 cm on the axis). Every value matches lesson-answers.py: exp-1 B_m 30,0 / 15,5 / 9,15 / 2,87 µT and θ 65,0° / 47,9° / 33,2° / 11,6°; the ratio 10,4 (10,3 from the rounded readouts, inside the 4 % tolerance); exp-2 θ = 90°, −90°, 90° at φ = 0°, 90°, 180°.
- Worked example: B_m = B_h tan θ = 17,9 µT ≈ 18 µT, and B_h/cos 52° = 22,7 µT. Kaava: B_h = 14,3 µT and B_v = 50,0 µT at 52 µT and 74°. Figure: 24,4 µT at 55,0°.
- virhe 22,8 µT and 52°; siirto 37,6°, with its mistakes 55,0°, 59,0° and 52,4°. Pysähdy 50 µT, retrieval 500 m, exit ticket 5000 µT and a ratio of about 96.
- pred-1 and pred-2 each have exactly one correct option (about 3 µT; west). Every distractor's feedback is physically right, including the inverse-square explanation for a single pole and same-named poles repelling the needle's N end.
- exp-1 and exp-2 lock φ, the magnet and Earth's field, and r, the magnet and Earth's field, respectively. simState gives theta and Bm at those settings.
- The Earth-pole naming (bar-magnet S near the geographic north, and the name "magneettinen pohjoisnapa" by location) agrees across the theory, the misconception box, the summary and check-1. Para- and diamagnetism stay out of scope, as the täsmennys requires.
- check-2 (same-named poles whose type cannot be told without arrows) and the check-3 domain model answer are correct.
- The content hash was 0e043c98e021d77a at the start and at the end.
