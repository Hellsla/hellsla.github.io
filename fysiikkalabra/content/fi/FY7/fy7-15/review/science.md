VERDICT: PASS
CONTENT-HASH: a8ed4baa2b2f5b28

## Blocking

## Polish
- inquiry.json, `ennuste-kierto` (correct option), and lesson.md, Malusin laki — "aluksi hitaasti ja sitten nopeammin" leaves out that the decrease slows again near 90° — add "ja lopussa taas hitaammin". (Repeated.)
- inquiry.json, `tarkistus-3`, last criterion — asks for reading the table, which the prompt does not; a calculated 12,5 % is also right — "Kerron kokeen 1 taulukon tai laskun perusteella, että …". (Repeated.)

## Checked
- Changed assertion (simState.d = 20 for θ1 = 170°, θ3 = 10°) is right: a transmission axis is a line, so 160° apart is the acute angle 20°; cos² 160° = cos² 20° = 0.883 and I3 = 44.15 % either way.
- Run on this page: 170°/10° shows 20°, 180°/0° shows 0°, 0°/90° shows 90°, 0°/95° shows 85°; I3 and cos² agree with each. `test_sims.py fy7-15` passes.
- No text, `calc` box or experiment contradicts the acute angle; the experiments with two films use 0–90°.
- Read in full: lesson.md, inquiry.json, exit-ticket.json, sim.js.
- Figures (rendered): four option graphs, cos² graph, components, Brewster, fit, three films, glare: directions and values agree with the text.
- Recomputed: Malus shares, two- and three-film series, Brewster 53.1° and 56.3°, worked example 281.8 W/m², fit 360.7 lx, 14.6 lx and ±2.4 lx, lake 2.128 m, laser 2.066 mW, every listed mistake value.
- Experiments: each locks the other parameters that matter and varies one; model limits are stated.
- One correct option in each choice task; distractors and feedback right.
