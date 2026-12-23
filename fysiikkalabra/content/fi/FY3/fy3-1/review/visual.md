VERDICT: FAIL
CONTENT-HASH: 30e1de784f8879b3

## Blocking
- [Major] lessons/FY3/fy3-1/sim.js, weight arrow at small and middle weights (sim-390, sim-1280; own renders) — the clipping and the uniform floor are fixed, but on the single 2480 N scale the arrow at the default state (10 kg, Maa, 98 N) is about 4 canvas px, roughly 2 px on a phone: a red speck on the weight's rim beside "G", not an arrow. 1 kg Kuu, 10 kg Maa and 30 kg Maa are specks or bare triangle heads; experiment 1 (10, 20, 30 kg) stays at 4–13 px. Käyttöohje tells the student to follow this arrow, so its direction and growth cannot be seen where the experiments are run — fix: keep strict proportionality but use two written ranges, e.g. 110 px = 300 N while G ≤ 300 N, otherwise 110 px = 2480 N, with the active arrow scale stated in the readout (fi, en, fi-easy); update sim-spec.md and check that the arrow stays inside the canvas in both ranges.

## Polish

## Checked
- contact-1, -2, -3, -4; sim-390, sim-1280; scene picture (webp).
- Own renders: sim at 1 kg Kuu, 10/30/100 kg Maa, 10/100 kg Jupiter at 390 and 1280. At 100 kg Jupiter the arrow now fits, head included.
- Own renders at 390: "virhe" (two-row formula, feedback open) and "siirto" (hints and solution open); formulas read well.
- check_layout.py rerun at 360 and 390: OK (the packet's 390 FAIL does not reproduce).
- The dark pointer line reads clearly and is not mistaken for a force.

## Scores
illustrations 3 · typography 5 · Finnish 5 · accessibility 4
