VERDICT: PASS
CONTENT-HASH: 36b735bd4dae210c

## Blocking

## Polish
- lesson.md "Towards the normal or away from it" — "the greater the difference between the refractive indices, the more the ray is refracted": what decides is the ratio n₂ : n₁ (C at this level). "ratio" would be exact. (carried over)
- lessons/FY7/fy7-10/lesson-answers.py "mittaus-inv" comment — says 0,674, but 1 : 1.4895 = 0.671 (inquiry.json 0.671 is right). (carried over)

## Checked
- sim.js diff vs origin/main: drawing only (material gradient, a line of light under the surface, a lit spot at the hit point, beam halo and core, laser shading). state(), Fresnel R and T, the ray directions, the arcs, the labels, the adapter and simState are unchanged. The sim.js in this packet is identical to the Finnish one.
- Brightness still shows the share: the halo and the core scale with each ray's alpha. In the before/after captures at 75° the reflected ray stays fainter. In TIR only the reflected ray is drawn, fully bright. The geometry is unchanged. The English 1280 px capture shows the new drawing with 40° → 28.9°, R = 2.4 % and English labels.
- The gradient is faint and does not suggest a non-uniform medium. Air stays plain. The model box still says the materials are uniform.
- One script with my own formulas, compared with the text: the worked example (0.6159, 38.0°, 2.26·10⁸ m/s); diamond 1.24·10⁸; glass at 40° → 25°; R 4.3 / 2.0 %; the graph (48.8 / 24.4°); koe-1 (22.1 / 40.6°, ratios 1.36 / 1.48, ×1.84); koe-2 (35.2 / 30.9 / 30.3 / 18.5°, 0.766); the fit (A 1.4895, B −0.004, ΔA 0.016, (0.60; 0.89)); the mistakes 0.671 and 1.79; the row ratios 1.42 / 1.49; nopeus 2.01 (4.47); siirto 41.7° (25.9 / 22.1 / 39.9); oil 1.47 (0.680 / 1.59); exit ticket 25°, 50°, 1.33. All agree.
- The sim's unpolarised Fresnel R is right: 2.0 % at 0°, 2.4 % at 40°, 35 % at 80°.
- koe-1 locks m1 and m2 and varies alpha; koe-2 locks m1 and alpha and varies m2. The measured keys are in simState.
- Each choice item has exactly one correct option, and the distractors' feedback is correct physics.
- The English text gives the same physics and numbers as the Finnish text; the decimal points are consistent.
- The hash was 36b735bd4dae210c at both the start and the end.
