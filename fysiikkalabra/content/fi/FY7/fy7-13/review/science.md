VERDICT: PASS
CONTENT-HASH: 08e049fd050ebab9

## Blocking

## Polish
- assets/sims/fy7/fy7-13/sim.js:114 — the screen's 10 cm scale ticks are missing: `lab()` calls `noStroke()` after the first label, so only the tick at −90 is drawn (seen at 1280 px in the grating and slit modes) — set the stroke again inside the loop, or draw all ticks before the labels.
- lesson.md:94, figure "white" — in the strip the third-order spectrum is painted over the second, so the second order ends at yellow and its red (46 cm) is not seen, although the text and aria-label say red is outermost — blend the overlap, or let the red show.
- inquiry.json:106, `calc` — covers only the grating — add one sentence on the slit modes: d is the slit separation, and the slit width sets the envelope.
- assets/sims/fy7/fy7-13/sim.js:182, `pattern()` — the screen's light is drawn as I^0,6, so faint maxima look brighter than the curve says — mention it in `model`.
- lesson-answers.py:46, 50, comments — 42,34 and 28,05 cm should be 42,35 and 28,04; the computed values are right.

## Checked
- Round 1's blocking item is fixed: `model` says the intensity is relative to the pattern's maximum and that the graph does not show the dimming; it also says the slits are not to scale.
- All lesson and inquiry numbers, `mistakes` included, recomputed with own formulas: all agree.
- Worked example: 11,20°, 647 nm; symbolic first; the tangent check (660 nm) is a real check.
- Mittaus: 533 nm (530–536 nm); first order 531 nm (526–536 nm).
- Transfer 61,4° and sodium 36,1°: right model, no second order for the DVD.
- Choices: exactly one correct each; distractor feedback physically right.
- Experiments: `raot` and the other controls are locked, one parameter varies; `simState` run in the browser gives θ₁ and x₁ as the texts say.
- Slit modes run: sinc² and cos²; first minimum 34,4 cm at b = 2 µm and 85,5 cm at 1 µm, so a narrower slit widens the pattern.
- Figures: path-difference triangle, setup scale, white-light angles, 8-slit curve.
- Conditions stated (perpendicular incidence, kλ < d, coherence); scope within FY7.
