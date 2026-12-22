VERDICT: PASS
CONTENT-HASH: 03ef08d6cc4a9be2

## Blocking

## Polish
- lesson.md "Summary", 2nd bullet — the extra energy in the Ravenscraft data is said to go into "internal energy of the coils", while the interpret solution says "coils and electronics" — add "and electronics" so the two agree.

## Checked
- sim.js diff against origin/main: only drawing changed (gradients, a shadow, glow on the through-lines and the graph curve, a halo on the point); the physics, STEP, state(), simState, sliders and adapter are unchanged. Before/after captures show identical lines, curve and point. The English koe-1 capture reads 0.501 µWb and 4.404 V at z = 3 mm, R1 = 20 mm, with English labels.
- Sim numbers recomputed with my own Neumann double integral: 4.404/1.957/0.869/0.445 V at 3/10/20/30 mm, share 19.74 %, half at about 9 mm, R1 sweep at 20 mm 0.285/0.869/1.211/1.247/1.229 V (best 35 mm). At 3 mm the best R1 is 20 mm, so "true close up" in the prediction-2 feedback holds. Six lines at 3 mm and one at 20 mm.
- koe-1/koe-2: the initial, locked and varied values isolate the varied parameter; the measured keys exist in simState.
- Numeric answers and mistakes: 19.74 % (80.26, 506.6), 47.34 % (6.75, 147.3, 32.13), transfer 0.775 mT (9.30, 4.87, 7.75·10⁻⁵ mT; about 15 × the Earth's 52 µT), check 25.1 % (40, 74.9), exit ticket 20 dB, error-spotting 1 %.
- Fibre: 4.9 µs/km, half at 16.7 km, 1.58 % after 100 km, stop-and-think 9.0 dB → 13 %, worked example 16 dB → 0.050 mW, and the 2.5 % check is real.
- Graph to scale: the 25 km points (35.5 %, 15.8 %) and the 16.7 km marker agree with the axis scale.
- Hob: the eddy current runs opposite to the coil current (instantaneous Lenz picture, C); no current in the glass. The steel versus aluminium explanation (ferromagnetism, thin high-resistance layer) is correct, and so is "does not physically require ferromagnetism".
- Charger figure and sim description agree (darker lines through the receiver, arrow up, consistent with × right and • left).
- Four predictions, the review item, the error-spotting item and check-1: exactly one correct option each, every distractor's feedback is right, and the reveal gates are correct.
- Scope within FY7 (induction, eddy currents, transformer, total internal reflection; dB from FY5). The English text matches the Finnish physics throughout.
