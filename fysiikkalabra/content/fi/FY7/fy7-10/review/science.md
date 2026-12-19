VERDICT: PASS
CONTENT-HASH: bb3547187c2daaf1

## Blocking

## Polish
- lesson.md "Kohti normaalia tai siitä poispäin" — "Mitä suurempi on taitekertoimien ero, sitä enemmän säde taittuu": what decides is the ratio n₂ : n₁, not the difference (C at this level). "suhde" would be exact. (carried over)
- lessons/FY7/fy7-10/lesson-answers.py "mittaus-inv" comment — says 0,674, but 1 : 1,4895 = 0,671 (the inquiry.json value 0,671 is right). (carried over)

## Checked
- sim.js diff vs origin/main: drawing only (material gradient, a line of light under the surface, a lit spot at the hit point, beam halo and core, laser shading). state(), the Fresnel R and T, the ray directions, the arcs, the labels, the adapter and simState are unchanged.
- Brightness still shows the share: the halo and the core scale with each ray's own alpha. In the before/after captures at 75° the reflected ray stays fainter than the refracted one. In total internal reflection only the reflected ray is drawn, fully bright.
- The gradient is faint (+7 / ×0,955) and does not suggest a non-uniform medium. Air stays plain. The model box still says the materials are uniform.
- One script with my own formulas, compared with lesson-answers.py, all agree: the worked example (38,0°, 2,26·10⁸ m/s); R 4,3 / 2,0 %; the figure (35,2°); the graph (48,8 / 24,4°); koe-1 (22,1 / 40,6°, ratios 1,36 / 1,48, ×1,84); koe-2 (35,2 / 30,9 / 30,3 / 18,5°); the fit (A 1,4895, B −0,004, ΔA 0,016, (0,60; 0,89)); the mistakes 0,671 and 1,79; the row ratios 1,42 / 1,49; nopeus 2,01 (4,47); siirto 41,7° (25,9 / 22,1 / 39,9); öljy 1,47 (0,680 / 1,59); exit ticket 1,33.
- The sim's Fresnel R (unpolarised) is right: 2,0 % at 0°, 2,4 % at 40°, 34,7 % at 80°.
- koe-1 locks m1 and m2 and varies alpha; koe-2 locks m1 and alpha and varies m2. Every measured key is in simState.
- Every prediction and check has exactly one correct option, and the distractors' feedback gives correct physics and numbers.
- Partial reflection and Brewster are stated correctly. The model box states the limits: 589 nm, smooth surface, no absorption, model values.
- The apparent-depth and straw explanations name the mechanism (refraction away from the normal, rays traced back along straight lines).
- The hash was bb3547187c2daaf1 at both the start and the end.
