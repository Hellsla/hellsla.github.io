VERDICT: PASS
CONTENT-HASH: 6fd4d74b9c86b254

## Blocking

## Polish
- inquiry.json exp-1 question solution ("with more accurate model values the ratio is $10.4$"); lesson-answers.py comment "10,4" — the model gives 30.00 : 2.87 = 10.45, which rounds to 10.5. The 4 % tolerance accepts 10–10.5, so no student is marked wrong. Fix: write "about $10.5$" (or keep `answer` 10.45).
- inquiry.json simulaatio `model` — the field is a two-pole model; adding "a real magnet's field near its ends differs" would make the limit explicit (C as it stands).

## Checked
- sim.js diff vs origin/main: only drawing changed (wood grain, vignette, magnet/compass gradients, pale edge under field lines, upArrow, needle shading, H = 400 in place of p.height for the drawn picture). magnetField, model, the needle dynamics, the adapter, simState and the pointer mapping (still p.height) are unchanged; N half of the needle is still the arrow-shaped, reddish one, matching the magnet's N colour.
- After-captures (Earth off, φ = 90°; N west with grid, 390/1280 px): the needle points west beside the magnet, east on the axis, the grid and field lines agree with the pole model; the new shading hides no label or arrow, and nothing misleads.
- One script recomputed the sim model: B_m 30.0 / 15.5 / 9.15 / 2.87 µT and θ 65.0 / 47.9 / 33.2 / 11.6° at 10/12/14/20 cm; exp-2 θ = 90°, −90°, 90° at φ = 0, 90, 180°; the flipped magnet −65.0°. Every inquiry number and model answer matches.
- pred-1 (≈ 3 µT correct, others wrong with correct reasons), pred-2 (west), exp-2 choice and its feedback: physics right, one correct option each.
- Worked example 14·tan 52° = 17.9 → 18 µT, total 22.7 µT both ways; formula figures 24.4 µT/55.0°, B_h = 14.3, B_v = 50.0 µT.
- virhe 22.8 µT, 52°; siirto 37.6° with mistakes 55.0, 59.0, 52.4° all correctly diagnosed; 38° within tolerance.
- Experiment setups lock φ, magnet and Earth (exp-1) and r, magnet and Earth (exp-2); simState gives `theta`, `Bm` at those values.
- Earth's field: bar-magnet S near geographic N with the naming caveat, declination 10–15° E, inclination 73–79°, 52 µT, Curie point 770 °C, 45 T hybrid magnet: right.
- check-1, check-2 (like poles, kind undeterminable), check-3 and exit ticket (5000 µT, ≈ 96×) consistent with theory.
- Scope: ferromagnetism, dipole, field, Earth's field only; no para-/diamagnetism taught (aluminium "not noticeably magnetised" is a fair C).
