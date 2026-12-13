VERDICT: PASS
CONTENT-HASH: 7b4ad8453ac40903

## Blocking

## Polish

## Checked
- Rendered the current `_opt_axis` figures from lessons/FY7/fy7-3/figures.py. Each curve is 1 + (e − 1)(1 − b(x))/(1 − b(1)), where b is the finite-coil axial profile (L = 20 cm, R = 2 cm). The b(z) code is the right formula: the mean of the two end cosines, normalised to the centre value.
- Recomputed b at x = 0.25, 0.5, 0.75, 0.9 and 1: 0.996, 0.979, 0.905, 0.735 and 0.507. The correct option's curve (opt-axis-half) gives 0.996, 0.979, 0.903, 0.731 and 0.500. That is the model's own profile, flat in the middle and falling only near the end. My previous Blocking finding is fixed.
- The distractor curves end at 1, 0.05 and 1.4 and are flat over the middle. Each matches its option text. The flat curve is no longer the only uniform-looking profile.
- Alt texts (Finnish in figures.py; English in figures.json) say "stays nearly flat in the middle and falls/rises … at the end", which agrees with lesson.md ("almost uniform inside") and the feedback.
- Prediction 2 numbers recomputed: 2.46 mT at the centre and 1.25 mT at the end (ratio 0.507). Two centimetres beyond the end, b = 0.147, so 0.36 mT. The feedback is right, and exactly one option is correct.
- Check 1 opt-wire figures are unchanged from my previous check: ccw is the only correct one, and cw, radial and all-same show exactly the errors their feedback names.
- The diff adds only `layout: figures` and the figure ids. No option text, correct flag or feedback changed.
- Hash the same at the start and at the end.
