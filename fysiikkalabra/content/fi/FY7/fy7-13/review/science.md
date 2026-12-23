VERDICT: PASS
CONTENT-HASH: 893d6d85f7f35ee2

## Blocking

## Polish
- lesson.md:94, figure "white" — in the strip the third-order spectrum is painted over the second, so the second order's red (46 cm) is not seen, although the aria-label says red is at its outer edge — blend the overlap, or let the red show.
- inquiry.json:106, `calc` — covers only the grating — add a sentence on the slit modes: d is the slit separation, and the slit width sets the envelope.
- assets/sims/fy7/fy7-13/sim.js:182, `pattern()` — the screen's light is drawn as I^0,6, so faint maxima look brighter than the curve says — mention it in `model`.
- lesson-answers.py:46, 50, 81, comments — 42,34 cm, 28,05 cm and 36,08° should be 42,35 cm, 28,04 cm and 36,09°; the computed values are right.

## Checked
- The change since the last PASS: all 10 cm ticks of the screen's scale are drawn in the grating and slit modes; the model is unchanged.
- Lesson and inquiry numbers, `mistakes` included, recomputed with own formulas: all agree.
- Worked example: 11,20°, 647 nm; symbolic first; the tangent check (660 nm) is a real check.
- Mittaus: 533 nm (530–536 nm); first order 531 nm (526–536 nm).
- Transfer 61,4° and sodium 36,1°: right model; no second order for the DVD.
- Choices: exactly one correct each; distractor feedback physically right.
- Experiments run in the browser: θ₁, x₁ and the number of maxima match own formulas at seven settings; `raot` and the other controls are locked.
- Slit modes run: first minimum 34,4 cm at b = 2 µm, 85,5 cm at 1 µm, two-slit maxima 6,5 cm apart near the centre; the normalised intensity is stated.
- Figures: path-difference triangle, setup, white-light angles, 8-slit curve (side maxima at most 5 %).
- Conditions stated (perpendicular incidence, kλ < d, coherence); scope within FY7.
