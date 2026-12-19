VERDICT: PASS
CONTENT-HASH: 22014d42bcd11bf9

## Blocking

## Polish

## Checked
- Simulation change (work queue 91): it only draws. It adds a core gradient, a metal laser tube, ray halos and glow dots at the wall hits. `state()`, the ray geometry, the leak branch, β, `simState` and the controls are the same as before. The before/after captures show the same geometry. The English sim capture at 390 px shows the right readout (θ 10°: α 83.26°, α_r 80.57°, θ1 6.74°) and English labels.
- Sim model: sin θ = n1 sin θ1, α = 90° − θ1, sin α_r = n2 : n1, n1 sin α = n2 sin β. This matches `calc`, the Key idea text and the model box, which says the dimming is only an illustration.
- I recomputed everything in one script: water α_r 48.75°, 30° → 41.68°; glass 41.81°, diamond 24.41°, n = 2.00 → 30.0°, 1.60 → 38.68°; v = 2.04·10⁸ m/s; worked example 0.9865, 80.57°, 83° > α_r.
- Sim α at θ 0/10/14/15/20/30° is 90.00/83.26/80.59/79.93/76.64/70.25°. α_r for n2 1.00/1.33/1.40/1.46 is 42.51/63.98/71.08/80.57°. The koe-1 limit is 14.03°, so 14° is right and the mistakes (15, 80.57) are real mistakes. Koe 2 leaks when n2 > 1.393, which matches the conclusion's model answer.
- Siirto 5.7428 ms; the mistakes are 3.907, 2.658 and 0.0057. The virhe refraction angle is 40.6°, and its distractor 41.2° (the complement of 48.8°) is wrong. Check-2 is 69.98° with mistakes 20.02° and 0.9396. The recall angle is 19.7°.
- Diamond figure: facet 38°, first incidence 38° (between 24.4° and 41.8°), second 66° (TIR). The English graph labels and points match the curve.
- Predictions: exactly one correct option in each. Every distractor's feedback gives the right physics and the model values.
- Koe 1 locks n2 at 1.46 and varies θ. Koe 2 locks θ at 30° and varies n2. `simState` gives `alpha` and `alphar`.
- TIR conditions are stated (n1 > n2, α > α_r, lossless, evanescent field). The fibre's half-power length (~15 km at 1550 nm) is realistic. The axial-ray assumption is stated for t = ns/c.
- Scope: total internal reflection is a LOPS FY7 central content. The English text matches the Finnish physics and numbers.
