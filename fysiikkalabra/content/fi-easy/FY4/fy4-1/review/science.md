VERDICT: PASS
CONTENT-HASH: 581e6c008269213b

## Blocking

## Polish
- inquiry.json:539 (check-3 criterion) — "paikka ja siirtymä metreinä, nopeus metreinä sekunnissa" while the task's own data (and the model answer) are in km and give no speed; a student who answers in km fails a criterion the task does not ask for — word it as "pituuksille pituuden yksikkö (m tai km), nopeudelle pituus jaettuna ajalla" or drop the units clause.
- inquiry.json pred-1 option figures (fy4-1/opt-*) — A is blue and solid, B orange and dashed, the opposite of the simulation (A orange, the other cart blue) that the student uses to test the prediction straight afterwards; consider matching the sim's colours.

## Checked
- sim.js (the change): physics functions `vel`, `pos`, `path`, `X`, `GX`, `GY` and `window.simState` keys (tapaus, t, xA, x2, sA, s2, vA, v2) unchanged in content; new drawing is presentation only: cart, arrow and stroboscopic marks centred on X(x); arrow length |v|·14 px, proportional (B 56 px vs A 28 px); speed streaks ∝ |v| and only while running; wheel turn angle = track distance (10,8 px/m)/5,5 px, rolls without slipping and reverses with direction.
- Captures after the change (c3 t = 6 s: A and D both at 12 m on track and graph; c4 t = 10 s: E back at 0, kink points 4 s/8 m and 6 s/8 m; run at t ≈ 3,2 s): positions on the track agree with the ruler and the graph; nothing in the new scenery (sky, hills, lanes in depth) reads as a slope or alters a position.
- Case 4 model: path 16 m, Δx = 0, standing 4–6 s, stated in the sim's `model` box; constant-velocity, no-friction limits stated.
- One script recomputed every lesson/inquiry number with my own formulas; all equal lesson-answers.py: vB 4,0, vD −3,0, meeting 6 s at 12 m, virhe −3,0 m/s, siirto 39 m (x₀ = −11 m; mistakes 50, 74, 5,0), check-2 13 m (origin at 4,8 s), example 2,5 m/s and 170 m (9 km/h), retrieval 15 / 7,5 / 0,25.
- Robot data: least squares slope 1,494 m/s, intercept 4,10 m, standard error 0,029 m/s, matches "1,49 ± 0,03"; answer 1,5 with mistakes 1,91, 1,3, 0,67 correct.
- Figures to scale checked by coordinates: displacement (+6 m, −5 m), jogger graph (20→120→170 m), data points and fitted line (4,1→19,1 m), round-trip graph (8 m plateau 4–6 s); prediction figures match their option texts.
- Every prediction and check has exactly one correct option; distractor feedback physically right.
- Experiments: tapaus locked, t varied on a 0,5 s slider, measured keys xA and x2 present in simState.
- Definitions (paikka, siirtymä, matka, nopeus, vauhti, keskinopeus) agree with glossary and summary; vector overline notation used; "edellä" in pred-2 qualified by the positive direction (guardrail higher-line).
- Worked example symbolic first; x = x₁ + vt justified by t₁ = 0.
