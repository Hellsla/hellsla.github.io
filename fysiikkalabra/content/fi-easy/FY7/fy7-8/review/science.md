VERDICT: PASS
CONTENT-HASH: 7c0f41b4b2b8c452

## Blocking

## Polish
- assets/sims/fy7/fy7-8/sim.js:851 — one heat-shimmer wave already shows at 0,5–2 % loss (0,75 % at the default 400 kV); existing behaviour, unchanged by this diff — consider starting the shimmer at a larger share.

## Checked
- Diff against origin/main: only drawing code changed; `state()`, simState, adapter, sliders, ranges and labels unchanged; the picture's new glow and window light follow the model's loss share and delivered share, nothing new can mislead.
- Captures before/after at 390 and 1280 px (default, 50 kV, 110 kV/500 MW/300 km, 20 kV impossible): same readouts and bar lengths; impossible state shows P_perille 0 MW and P_h > P.
- One script recomputed all 37 lesson numbers: all agree (1980 kierrosta, 81,82 A → 82 A, 9,0 MW; 2000/1000/500 A, 24/6,0/1,5 MW, 0,75 %; 720 kW and mistakes 1 512 500 / 2,4 / 0,72; 0,2609 A, 95,8 A; 11,5 V; 1 : 9; 230 V).
- Clear-Finnish text keeps every physical condition of the Finnish lesson: ideal transformer, tehollisia arvoja, DC only a switching pulse, U not across the line resistance, simplified two-wire model, three-phase √3 U I cos φ.
- Energy wording: "muuttuu johdon sisäenergiaksi. Se siirtyy lämpönä ympäristöön" follows the guardrail.
- Loss graph (6,0 Ω, 200 MW; 12 %, 3,0 %, 0,75 %) to scale.
- Predictions, Etsi virhe, check 1: exactly one correct option each; distractor feedback correct (the 2,4 mistake now says "jännitehäviö, ei teho", correct).
- koe-1 isolates U (P, l locked); simState gives I, Ph, osuus; 50 kV row valid (threshold 34,6 kV).
- Solutions of siirto and tarkistus-2 complete, symbolic first, rounding justified; explain models and exit ticket agree with the theory.
