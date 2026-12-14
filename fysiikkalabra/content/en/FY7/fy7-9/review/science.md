VERDICT: PASS
CONTENT-HASH: 2b8aecd0f395032c

## Blocking

## Polish

## Checked
- Delta: Prediction 1 now `layout: figures`, with a figure key on each option. The texts, the correct flag (peak halves) and the feedback are unchanged.
- Recomputed with Wien's law, λ_max = b/T, b = 2.898·10⁻³ m·K: 966 nm at 3000 K and 483 nm at 6000 K. The feedback numbers and "λ_max T stays the same" are right, and exactly one option is correct.
- opt-peak-half/double/taller/quarter (figures.py `_opt_peak`, peak at λ0/2, 2λ0, λ0, λ0/4 on the same dashed 3000 K Planck curve): each marker matches its option text, and no figure gives away the verdict.
- Each figure draws only a marker for the new peak, not the new curve's shape. The descriptions (figures.json) say that the hotter body's peak is always higher (true: Planck curves for different T never cross) and that the marker height is not to scale (the real 6000 K peak is 2⁵ = 32 times higher). So the drawing leaves no wrong quantitative picture.
- The distractors' feedback (shift to shorter wavelengths, the colour change, inverse proportionality) is still right.
- The hash changed during the review (e7b1d5a9635adad7 → 2b8aecd0f395032c, commit f659349cd3: `_opt_peak` h 1.0 → 1.6 and the "always higher, not to scale" sentence). I re-judged that change: the markers above the 3000 K peak are right (a hotter Planck curve is higher everywhere). Hash stable at 2b8aecd0f395032c at the end.
