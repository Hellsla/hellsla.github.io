VERDICT: PASS
CONTENT-HASH: 4229b64097f24935

## Blocking

## Polish
- assets/sims/fy1/fy1-1/sim.js:1372 — at galaxy scale (L ≈ 21) the new backdrop draws foreground stars with glints about the size of the Milky Way's own star dots. A student could read them as stars between the galaxies, as large as the galaxy. — fade the `far` stars out above about L = 19, or add a sentence to the model box saying that the starry background is decoration.
- assets/sims/fy1/fy1-1/sim.js:1373 — at atomic scale the soft blue `DUST`/`DEEP` blobs drift behind the atoms and can look like particles or electrons. — keep them fainter than the electron cloud, or mention them in the model box with the other illustrations.
- lessons/FY1/fy1-1/sim-spec.md — says objects show from "1/2000" of the view. The code (fadeIn reaches 0,5 at about 0,48 px, so about 1/1200 of the view) and the `calc` box ("noin 1/1000–3") say otherwise. — make the spec say 1/1000 (not student-facing).
- lesson.md:304 (object-types aria-label) — gives the neutron star as 2·10⁴ m and the Orion Nebula as 2·10¹⁷ m. The dots are placed at 2,4·10⁴ m and 2,3·10¹⁷ m, as in the sim. — use the same values in the label.

## Checked
- One script recomputed every inquiry number with my own formulas, and every one matches lesson-answers.py: exp-1 Δn = 5 (ratio 6,47·10⁴, log 4,81); exp-2 Δn = 8; exp-3 midpoint −4; siirto 12 732 km (mistakes 40 000 / 6366 / 111); check-2 57 917 (inverse 1,73·10⁻⁵); reflect 42 and 62; 4 ly = 3,78·10¹⁶ m; 93·10⁹ ly; Sun/Earth 109 (volume 1,3·10⁶); e-repulsion/gravity 1,24·10³⁶; Sgr A* event-horizon diameter 2,54·10¹⁰ m.
- Experiment setups, using the sim's `mainObj` rule: L = −9 → water (n = −10), L = 7,7 → Earth (7), L = 27,5 → universe (27), L = −34 → Planck (−35), hair n = −4. Each intro's "Alussa lähin kohde" is right, and `kohdeExp` gives the measured values.
- Sizes in OBJ against reference values (nuclei, atoms, H₂O, Neptune 30,07 AU, heliopause 120 AU, Oort cloud 10⁵ AU, Proxima, Orion, LMC, Milky Way, M31, Local Group, Virgo, Laniakea, universe): all are rounded correctly.
- scale-axis figure: 11,8 px per decade, and all eight markers are to scale as the figure claims. object-types axis positions are to scale too.
- The work-queue 91 diff touches only `backdrop`, `glint`, the floor shadows and the map styling. No size, position, label, `simState` key or control depends on them. DRAW pictures still use S = d/W·560 (captures at L = −10, 1,2, 4,2, 9,6 and 21,2 confirm the brackets).
- Predictions, tunnista, vuorovaikutukset, virhe, the checks and menetelmat: exactly one correct option in each, and every distractor's feedback is physically right.
- Planck length, quark limit 10⁻¹⁸ m, observable vs whole universe and the Voyager/heliopause/Oort claims: the conditions are stated (C-level simplifications only).
- The worked example takes all seven stages, solves symbolically first, rounds to two figures as the data does, and its reasonableness check is a real check.
- The exit ticket's residual strong interaction and its range of about 10⁻¹⁵ m agree with the theory.
- The scope stays inside FY1 central contents and the teacher's brief of 2026-10-28 (qualitative structure, no QM or cosmology equations).
