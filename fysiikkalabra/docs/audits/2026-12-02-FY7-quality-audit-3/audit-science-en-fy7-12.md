VERDICT: PASS
CONTENT-HASH: dd987eeea719edd7

## Blocking

## Polish
- inquiry.json check-1 correct feedback — "Only then would the angle of refraction exceed 90°" suggests a real angle above 90° — say "the law of refraction would need a sine greater than one, so there is no refracted ray", as lesson.md already does (Minor).
- lesson.md "Information as light pulses" — the 15 km half-power distance (≈ 0.2 dB/km at 1550 nm) and the 50–100 km amplifier spacing are right but unsourced, while C-Lion1 has a source; add one source line (Minor).
- lesson.md "The travel time of light in a fibre" — $n \approx 1.47$ here and $1.48$ for the core elsewhere; one clause saying the core index is about 1.47–1.48 would stop students asking which one is right (Minor).

## Checked
- One script recomputed every number with my own formulas: water 30° → 41.7°, critical angles 48.8°/41.8°/24.4°/30.0°/38.7°/70.0°, worked example 80.57°, sim α at θ = 0/10/14/15/30°, α_r for n₂ = 1.00/1.33/1.40/1.46, koe-1 limit 14.03° → 14, koe-2 leak threshold n₂ = 1.393, siirto 5.743 ms and its three mistake values, virhe 40.6°, kertaus 19.7°. All match lesson-answers.py and the text.
- Graph "to scale": the three marked points and the curve's end (n = 2.6, 22.6°) land on the right pixels.
- Diamond figure geometry (38° facets): first hit 38° (TIR in diamond, leaks in glass, refracts out at 67°), second hit 66° (> 24.4°, TIR), the exit ray goes through the crown facet. The aria-label and the text are right.
- Critical-angle formula: derived from the law of refraction, its condition $n_1 > n_2$ is stated, and the angle is measured from the normal. The evanescent field and the lossless condition are stated correctly (C level).
- sim.js implements the stated model (end-face refraction, α = 90° − θ₁, sin α_r = n₂/n₁, refracted β). Its limits (not to scale, no end-face reflection, illustrative dimming) are given in `model`. simState has `alpha` and `alphar`, and the adapter exposes `theta` and `n2`.
- Experiments: koe-1 locks n₂ and varies θ; koe-2 locks θ and varies n₂. Each isolates its varied parameter, and the conclusion's model answer agrees with the model values.
- Predictions, virhe and check-1 each have exactly one correct option. Every distractor's feedback is right.
- Fibre physics (cladding role, bend loss, modal-spread remark, 1550 nm window): correct at C level. No later-course physics.
- Exit ticket and summary agree with the theory.

## Scores
- Dimension 1 (physics correctness): 5. No errors, conditions stated, numbers verified.
- Dimension 6, physics consistency: 5. Theory, inquiry, sim, figures and exit ticket all use the same values and the same condition.
- Findings: all three Minor, none A/B.
