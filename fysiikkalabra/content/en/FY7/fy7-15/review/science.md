VERDICT: PASS
CONTENT-HASH: e12643a16fc5fb83

## Blocking

## Polish
- inquiry.json, `ennuste-kierto` (correct option), and lesson.md, Malus's law — "slowly at first and then faster" leaves out that the decrease slows again near 90° — add "and slowly again near $90^\circ$". (Repeated.)
- inquiry.json, `tarkistus-3`, last criterion — asks for reading the table, which the prompt does not — "I say, from the table of Experiment 1 or by calculation, that …". (Repeated.)

## Checked
- Changed assertion (simState.d = 20 for θ1 = 170°, θ3 = 10°) is right: a transmission axis is a line, so 160° apart is the acute angle 20°; cos² 160° = cos² 20° = 0.883 and I3 = 44.15 % either way.
- Run on this page: 170°/10° shows 20°, 180°/0° shows 0°, 0°/90° shows 90°, 0°/95° shows 85°; I3 and cos² agree with each. `test_sims.py fy7-15` passes.
- No text, `calc` box or experiment contradicts the acute angle; the experiments with two films use 0–90°.
- lesson.md, inquiry.json and exit ticket read against the Finnish: same physics. Numbers of inquiry.json (solutions included) and the exit ticket compared by script: no differences. The solutions' prose was compared by numbers only.
- Figures: judged on the Finnish page; the English labels were not viewed.
- Recomputed: Malus shares, two- and three-film series, Brewster 53.1° and 56.3°, worked example 281.8 W/m², fit 360.7 lx, 14.6 lx and ±2.4 lx, lake 2.128 m, laser 2.066 mW, every listed mistake value.
- Experiments: each locks the other parameters that matter and varies one; model limits are stated.
- One correct option in each choice task; distractors and feedback right.
