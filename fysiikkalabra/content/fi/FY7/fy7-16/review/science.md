VERDICT: PASS
CONTENT-HASH: 824db2506382584f

## Blocking

## Polish
- lesson.md "Tiivistelmä", 2nd bullet — the extra energy in the Ravenscraft data is said to go to "käämien sisäenergiaksi", while the interpret solution says "käämien ja elektroniikan" — add "ja elektroniikan" so the summary matches the solution.

## Checked
- sim.js diff against origin/main: only drawing changed (gradients, a shadow, glow on the through-lines and the graph curve, a halo on the point); phi1, e0Of, STEP, state(), simState, sliders and adapter are untouched. Before/after captures (4 states, 390 and 1280 px) show identical lines, curve and point.
- Sim numbers recomputed with my own Neumann double integral: e0(20 mm; 3/10/20/30 mm) = 4.404/1.957/0.869/0.445 V, Φ0(3 mm) = 0.501 µWb, share 19.74 %, half at about 9 mm (48.9 %), R1 sweep at 20 mm 0.285/0.869/1.211/1.247/1.229 V (best R1 = 35 mm), at 3 mm the best R1 is 20 mm (15 mm 2.35 V, 25 mm 3.62 V), so "Lähellä tämä pitää paikkansa" holds. Six lines at 3 mm and one at 20 mm (6.5 × 0.197 = 1.28).
- koe-1/koe-2: initial values, locked and varied parameters isolate the varied one; phi0, e0 and osuus exist in simState. The koe-2 capture shows 0.285 V, 0.032 µWb and 31.0 % at R1 = 10 mm, which match.
- Numeric answers and mistakes: 19.74 % (80.26, 506.6), 47.34 % (6.75, 147.3, 32.13), siirto 0.775 mT (9.30, 4.87, 7.75·10⁻⁵ mT, about 15 × the Earth's field), check 25.1 % (40, 74.9), exit 20 dB, virhe 1 %.
- Fibre: 4.9 µs/km, half at 16.7 km, 1.58 % after 100 km, pysähdy 9.0 dB → 12.6 %, worked example 16 dB → 0.0502 mW and its 2.5 % check.
- Graph to scale: the 25 km end points (35.5 %, 15.8 %) and the 16.7 km half-power marker agree with the pixel scale.
- Hob figure: the eddy currents run opposite to the coil (Lenz, instantaneous simplification, C); the glass carries no current. The ferromagnetic base plus skin-depth explanation and "ei fysikaalisesti edellytä ferromagneettisuutta" are correct.
- Charger figure: matches the sim model (6 lines and 1 line, darker lines through the receiver, arrow up).
- Predictions: exactly one correct option in each of the four, every distractor's feedback is physically right, and the ennuste-3/4 reveal gates are correct.
- Scope: induction, eddy currents, transformer, total internal reflection; dB is from FY5; nothing from FY8.
