VERDICT: PASS
CONTENT-HASH: dfb4bd846524b8a1

## Blocking

## Polish
- assets/sims/fy1/fy1-1/sim.js backdrop() — at galaxy and cosmic scales (view 10^21 m and up) the drifting specks and glinting background stars look like a field of single stars outside the galaxies. This is C level: the model box says "The drawings are illustrations", and the old version also had the star field. Optional: fade the specks out above about 10^19 m.

## Checked
- sim.js diff against the last passed version (0a1c91bc21..HEAD): only backdrop(), glint(), floor shadows, clipping at the ground line, map glow, and the whale, Sun, mountain and galaxy artwork changed. OBJ sizes, ext, VIEW, fadeIn/fadeOut, mainObj, goTo, simState keys and lab() texts are unchanged. The whale is still S long (snout at u=0, flukes at u=1) and floats in the sea. The new Sun limb darkening is physically right.
- Captures Lm10, L4, L21 and run at 1280 px: to scale (human 1.7 m ≈ 128 px against the 10^1 m bar; atom labels and sizes right); the backdrop hides no label, dot or bracket.
- simState at the experiments' initial L (worked out from the sim code, not run in the browser): exp-1 L=−9 → water molecule; exp-2 L=7.7 → Earth; exp-3 L=27.5 → universe. kohdeExp: water and atom −10, proton −15, quark −18, Earth 7, Sun 9, Neptune 13 (radius 4.5·10^12), Milky Way 21, universe 27, Planck −35 (goTo clamps to LMIN but lands on Planck), hair −4. The numeric answers 5 and −4 and pred-2's 8 follow.
- One script reproduced every lesson-answers.py value with my own formulas: worked example 6.47·10^4; siirto 12 732 km (mistakes 40 000, 6366, 111); check-2 57 917; kertaus 10^-3 m. The answers fall inside the tolerances.
- Physical values: Sgr A* event horizon 2·R_s = 2.54·10^10 m for 4.3·10^6 M☉; 93 Gly = 8.80·10^26 m; 4 ly = 3.8·10^16 m; Milky Way 10^5 ly = 9.5·10^20 m; Coulomb/gravity for two protons 1.2·10^36; atom 200 m stadium against a 5 mm pea gives 4·10^4.
- Figures: scale-axis positions −15.0, −10.0, −4.0, 0, 7.0, 9.0, 21.0, 27.0 at 11.8 px per order; object-types 4.38, 7.10, 9.13, 10.40, 17.37, 20.98. Both are to scale as their labels say.
- Distractor feedback numbers: Sun/Earth ≈ 109; Neptune to Proxima ≈ 10^4; Milky Way to universe ≈ 6 orders. Exactly one correct option in each choice item.
- The calc box's numbers agree with the code: the visibility limit (0.5 px → 1/1100 of the view) and the hydrogen atom at 62 px when the view is 10^-9 m.
- Lesson theory, summary, exit ticket and sim boxes agree with each other. The structure of matter, interactions and cosmology stay qualitative, inside the FY1 scope notes.
