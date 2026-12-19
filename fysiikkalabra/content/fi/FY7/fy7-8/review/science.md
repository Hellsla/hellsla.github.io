VERDICT: PASS
CONTENT-HASH: 481fdfaaae3ca241

## Blocking

## Polish
- assets/sims/fy7/fy7-8/sim.js:851 — one heat-shimmer wave already shows at 0,5–2 % loss (0,75 % at the default 400 kV), so the line looks visibly "hot" at a negligible loss; existing behaviour, unchanged by this diff — consider starting the shimmer at a larger share (e.g. 2 %).

## Checked
- Diff against origin/main: only drawing code changed (background and sky gradients, clouds, hills, shadows, box/trafo shading, line glow and pale edge, shimmer strokes, window glow, bar gradients); `state()`, simState, adapter, sliders, ranges and labels unchanged.
- New glow alpha `70·f` uses the same loss-share factor f as the line colour (skipped at f = 0); window glow scales with P_perille : P and is 0 in the impossible state: the picture still encodes the model, nothing new can mislead.
- Captures before/after (400 kV default, 50 kV/50 MW/100 km, 110 kV/500 MW/300 km, 20 kV impossible, 390 and 1280 px): readouts and bar lengths identical; 110 kV case I = 4545 A, P_h = 247,9 MW, P_perille = 252,1 MW recomputed; bars to one scale.
- Impossibility condition R I ≥ U ⇔ P_h ≥ P; threshold 34,6 kV at 200 MW/150 km, so the optional 50 kV row (96 MW, 48 %) is valid.
- One script recomputed all 37 numbers of lesson-answers.py with my own formulas: all agree (1980 turns, 81,82 A, 9,0 MW; 4000/2000/1000/500 A, 96/24/6,0/1,5 MW, 48/12/3,0/0,75 %; 720 kW and mistakes 1 512 500 / 2,4 / 0,72; 0,2609 A, 95,8 A; 11,5 V; 1 : 9; 229,8 V).
- Loss graph: plotted points (100 kV → y 179,6; 200 → 262,4; 400 → 283,1; curve top 24,5 % at 70 kV) match R P : U² to scale.
- Ideal transformer (U₁ : U₂ = N₁ : N₂ = I₂ : I₁, rms values), DC gives no induced voltage except at switching, P_h = R I² with U not across the line, two-wire model and three-phase √3 U I cos φ stated: correct and within FY7.
- Predictions: exactly one correct option each; distractor feedback (halving, U²/R, unchanged power; 24 V, 12 V) correct with model numbers.
- koe-1 isolates U (P, l locked); slider step 10 kV reaches 50/100/200/400; simState gives I, Ph, osuus.
- Energy wording "sisäenergiaksi, joka siirtyy lämpönä ympäristöön" follows the guardrail; explain models and exit ticket agree with the theory.
