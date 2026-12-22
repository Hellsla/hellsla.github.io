VERDICT: PASS
CONTENT-HASH: 82f36f1570996348

## Blocking

## Polish
- inquiry.json koe-2 (shared templates/inquiry.js:420) — recording at α₁ = 30° or below puts the word "null" in the results table, because violet does not leave the prism. The recommended 40–80° never do — show "–" for a null reading in the shared table.
- inquiry.json:67, 224 — "4,4°" for A = 70°, but the readout and the results table show 4,45 (4.446) — write 4,45.
- inquiry.json:86 — "palaa takaisin aurinkoa kohti, kääntyneenä noin 42°": the total turning in the theory is about 138°; 42° is the angle to the sun's direction — write "palaa takaisin aurinkoa kohti, noin 42°:n kulmassa auringon suuntaan nähden".
- lesson.md:96 — "violetti … noin 54°": the model gives 53.50° (red 50.50°) — "noin 53,5°" is closer.
- lesson.md:321 — "alle 42°:n korkeudella" omits "tasaisella maalla", which the theory states — add it.

## Checked
- Changed assertion: dd === null is right. At A = 60°, α₁ = 30° violet is totally reflected (n sin α₃ > 1), so δ_v and Δδ do not exist; the old 0 claimed "no deviation, no spread". In the browser dP = 51.07°, dV = dd = null, 6 colours leave.
- Simulation: Snell, total reflection and the sign of δ are right; my own δ matches at every setting tried. No ray meets the base first.
- Index data against the SCHOTT (N-BK7, F2) and Daimon–Masumura dispersion formulas: the table agrees within 0.0001.
- Koe 1: Δδ 0.527 / 0.702 / 0.942 / 1.395 / 4.446°. Koe 2: red 40.0° at 40°, minimum 38.43° at 49°, 50.25° at 80°. Flint 3.92°, water 0.85°. One parameter varies, the others are locked.
- Worked example 34.88° / 34.47°, difference 0.41°; error task 39.2 / 91.8 / 34.5°.
- Transfer 25.40 mm (mistakes 11.23 and 3464 mm); check 2 1945.9 km/s; crown glass 198 111 / 196 053 km/s.
- Rainbow by brute force: 42.30° at α = 59.5°, 40.63°; secondary 50.50° / 53.50°; θ(90°) = 14.7°.
- Figures: colour order, crossing rays in the droplet, the passing rays in the observer figure and all prism angles are right.
- Choice items: one correct option each, distractors wrong, feedback right.
- Text: the easy Finnish was read in full. Its simplifications and the key_concepts are correct, and "sivukaari" in the hook now matches the theory.
