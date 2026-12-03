VERDICT: PASS
CONTENT-HASH: ff7ad49ba795379d

## Blocking
None.

## Polish
- content/fi-easy/FY6/fy6-4/lesson.md (Kaava, paragraph before the graph) — "Se on aina yli $100\,\Omega$": the graph starts at $R_2 = 0$, where the series total is exactly $100\,\Omega$ — write "vähintään $100\,\Omega$" or "yli $100\,\Omega$, kun $R_2 > 0$".
- assets/sims/fy6/fy6-4/sim.js (setup) — the note line and the select labels are literals in sim.js, not in `lang/fi.json` `sims.*` (house rule, not physics).

## Checked
- Recomputed in one script with own formulas: retrieval 60 mA; koe-1 rows (40/30/20 mA, U1 4,0/3,0/2,0 V); koe-2 rows (I2 120/60/30 mA, I 180/120/90 mA, R 33,3/50/66,7 Ω); worked example (30 Ω, 90 Ω, 0,10 A, 3,0 V, 0,033 A, check 0,067 A and 6,0 V); Etsi virhe 0,083 1/Ω → 12 Ω; siirto 0,30 A and mistakes 0,109 / 0,60 (0,598) A; check 2 5,4 V and mistakes 3,6 / 4,5 / 9,0 V; misconception 0,20 A; exit ticket 115 Ω and 40 Ω. All agree with text and lesson-answers.py.
- Derivations of both formulas start from U = U1 + U2 / I = I1 + I2 and Ohm's law; ideal battery and zero wire resistance stated in Ydinajatus, the worked example, siirto, check 1 and the sim's model box.
- Causality: same current from one path and charge conservation; parallel branch keeps the source voltage so other branch currents stay; voltage as energy per charge into internal energy (P1 wording respected).
- Graph "mittakaavassa": pixel positions of both curves and the two marked points at R2 = 100 Ω reproduced to < 0,3 px.
- Parallel SVG topology: junctions, branch arrows, battery polarity and conventional current direction correct; series and mixed images and siirto figure (12 V, 20 Ω in series with 60 Ω ∥ 30 Ω) match their text and solution.
- Predictions: exactly one correct option each; every distractor's feedback names the misconception and quotes the right model values.
- Experiments: initial values, locks (mode, U, R1) isolate R2; measured keys I1mA, I2mA, U1, U2, ImA, R exist in `simState`; koe-2 capture shows 120 mA, 60,0 mA branches at the initial state.
- Sim `solve()` implements the lesson's model (series, parallel, single); glow follows I²R; dot pace proportional to wire current with a common scale factor, so branches add up; limits said in the model box (ideal parts, model values, dot speed not drift speed, electron direction).
- Check 1 (fridge, kettle in parallel): one correct option, feedback right; check 3 and conclusion model answers agree with theory.
- Scope: FY6 "vastusten kytkennät"; no capacitor or Kirchhoff loop material beyond the level.
