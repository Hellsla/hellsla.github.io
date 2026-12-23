VERDICT: PASS
CONTENT-HASH: 6c34ae2626a317cb

## Blocking
(none)

## Polish
- inquiry.json simulaatio `calc` — says an object is visible from about 1/1000 of the view width, but sim.js (fadeIn from 0.25 px, 0.25/560) and sim-spec.md say about 1/2000. Align the number.
- lesson.md "Earth's address" — "an estimated hundreds of billions of galaxies": recent estimates are from about 2·10^11 up to 2·10^12. "At least hundreds of billions" is safer.
- lesson.md atom/nucleus section — the stadium analogy (200 m, pea 5 mm) gives a ratio of about 4·10^4. This fits "tens of thousands", but the text could say "roughly".
- inquiry.json siirto solution — the reasonableness row nests a `$$` display block inside bold text. The physics is right; check the layout.

## Checked
- Recomputed in one script: the worked-example ratio 1.1e-10/1.7e-15 = 6.47e4, Δn = 5, Earth's diameter 12 732 km, Sun/neutron star 57 917, Sgr A* event horizon 4GM/c² = 2.54e10 m (M = 4.3e6 solar masses), 8.8e26 m = 9.3e10 ly, midpoint −4, Planck to universe 62 and proton to universe 42 orders. All agree with the text, answers and mistake values.
- Orders of magnitude (factor below about 3 rounds down): Planck −35, proton −15, atom −10, water −10, hair −4 (7e-5), Neptune orbit 13, Milky Way 21, universe 27. All match the simulation's `kohdeExp = round(log10 m)` and the figures.
- Figure positions are to scale: the scale-axis (11.8 px per order) and object-types (26 px per order) ticks agree with the stated sizes. The cosmic-address sizes (Virgo 10^24, Local Group 10^23, Neptune region 10^13, Moon orbit 10^9) are right.
- exp-1, exp-2 and exp-3 initial states (L = −9, 7.7, 27.5) give water, Earth and universe as the nearest object via `mainObj`. The jump menu lands on atom, proton, quark, Sun, Neptune orbit, Milky Way, Planck and hair. The experiments isolate the varied object and the measured key exists in `simState`.
- Predictions pred-1 and pred-2 each have exactly one correct option, and the distractor feedback is right (atom to person 10, Neptune to nearest star 3–4, a 10^36 EM/gravity ratio for two protons).
- The tunnista (neutron star), vuorovaikutukset (gravity, EM, strong, weak; K-40 β⁻) and virhe items have a single correct option each, with correct feedback.
- Physics claims hold: strong force residual and range, weak force in β⁻ and the Sun, black hole far-field gravity, heliopause about 120 AU versus the Oort cloud, observable versus whole universe. Scope stays qualitative and inside the FY1 brief.
- Sim model values and sources (He and Pb nuclei, DNA, Laniakea, Orion Nebula, 1 AU, Oort radius) are right. The `model` box states the rounding and the upper limit for the quark.
- Exit ticket, the check-3 model answer and the summary agree with the theory.
