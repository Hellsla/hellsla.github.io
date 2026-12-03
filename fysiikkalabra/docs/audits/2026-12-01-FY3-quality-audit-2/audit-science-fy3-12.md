VERDICT: PASS
CONTENT-HASH: 78a9c896b33e0f84

## Blocking

## Polish
- inquiry.json:487 (virhe, kelvin option feedback) — "muunnos ei muuta tulosta" is true of the correct difference, but converting properly (293 K − 263 K = 30 K) *does* change the student's 10 K; a student who tries it will find the feedback contradicts them. Minor — say "a difference is the same in K and °C, so no conversion is needed; the error is the sign of −10 °C".
- lesson.md:146 — "Ilman ilmakehää … −18 °C" keeps the 30 % reflection, part of which comes from clouds, so it is really the temperature "ilman kasvihuoneilmiötä (sama heijastus)", as the glossary's "efektiivinen säteilylämpötila" says. C-level, it leaves no wrong picture; consider "ilman kasvihuoneilmiötä". Minor.
- lessons/FY3/fy3-12/lesson-answers.py — it computes only kertaus-dU (and defines an unused g); the inquiry's 150 W/m², 3,0 K, 0,461 kWh, 140 W/m², the worked example's 1454 W / 34,9 kWh and the exit ticket's 300 W are not computed there. Minor — add them.
- inquiry.json:591 (check-2) — the 100 W/m² that passes straight to space is well above the observed atmospheric window (~40 W/m²); it is labelled an example value and the slab balance closes (290 in, 150 + 140 out), so fine; a note "mallin" would make the label explicit. Minor.

## Checked
- Recomputed all numbers in one script: σT⁴ at 255 K / 288 K = 240 / 391 W/m², T_eff with 30 % reflection = −18,6 °C; worked example 1454,4 W, 34,9 kWh; 150; 3,0 K (mistakes 3,6, 4,32); 45 W; 0,4608 kWh (mistakes 0,749, 460,8); 140 (atmosphere 290 in = 290 out); exit 300 W; ΔU = −3,0 kJ. All agree.
- Rounding: the worked example's two figures from U-values and ΔT; siirto's 0,46 kWh inside tolerance.
- Net transfer and two-way radiation use the guardrail wording; no "lämmöksi"; ΔU = Q + W used where kinetic and potential energy do not change.
- P = UAΔT stated with its steady-state condition; walls and windows added in parallel, solved symbolically first.
- Models: the energy-balance table states its simplifications (all sunlight absorbed at the surface, radiation only) and that the values are model values; λ = 1,2 W/(m²·K) and 3,6 W/m² match the accepted net feedback and CO₂-doubling forcing (≈3 K).
- Climate facts: 280 → over 420 ppm, imbalance ≈1 W/m² (≈510 TW), most of it stored in the oceans: correct.
- Every choice item has exactly one correct option; distractor feedback is right (conduction into vacuum, fire convection rising, "cold" not a substance, ozone vs greenhouse).
- Figures: the three transfer modes, energy balance (reflection, surface IR, CO₂ re-emitting up and down), wall profile 21 → −15 °C with ΔT = 36 K and most of the drop in the insulation: consistent with the text.
- Theory, summary, glossary, check-3 model answer and exit ticket say the same.
- Scope: FY3 goal "energiatasapaino ja lämmönsiirtyminen ilmastonmuutoksessa"; no later-course physics.

## Scores
- Dimension 1 (physics and mathematical correctness): 4 — everything correct and recomputed; only C-level imprecisions (the "ilman ilmakehää" wording, one feedback sentence that is too absolute).
- Dimension 6, physics part (models and data): 4 — every table is labelled model values, its assumptions stated, and the parameters are realistic; check-2's atmospheric-window value is a model number far from observation.
- Findings: all four Minor; no A or B.
