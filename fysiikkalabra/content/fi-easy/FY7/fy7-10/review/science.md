VERDICT: PASS
CONTENT-HASH: de45d22a44a4a5be

## Blocking

## Polish
- lesson.md "Kohti normaalia tai siitä poispäin" — "Mitä suurempi on taitekertoimien ero, sitä enemmän säde taittuu": what decides is the ratio n₂ : n₁, not the difference (C at this level). "suhde" would be exact. (carried over)
- lessons/FY7/fy7-10/lesson-answers.py "mittaus-inv" comment — says 0,674, but 1 : 1,4895 = 0,671 (the inquiry.json value 0,671 is right). (carried over)
- inquiry.json hints of nopeus, siirto and tarkistus-2 — a stray "." after the display block `$$…$$.` Delete it. (style; carried over)

## Checked
- sim.js (identical to the fi and en packets) diff vs origin/main: drawing only (material gradient, a line of light under the surface, a lit spot, beam halo and core, laser shading). The physics, R and T, the geometry, the labels, the adapter and simState are unchanged.
- The brightness cue holds: the halo and the core scale with each ray's own alpha. The before/after captures at 75° and in TIR keep the reflected-versus-refracted brightness order. The fi-easy 390 px capture shows 40° → 28,9°, R = 2,4 %.
- The gradient is faint and does not suggest a non-uniform medium. The model box says the materials are uniform and states the limits.
- I recomputed every number in one script with my own formulas. The easy-Finnish text has the same values as the Finnish text: the worked example (0,6159; 38,0°; 2,26·10⁸ m/s); diamond 1,24·10⁸; glass at 40° → 25°; R 4 / 2 %; the graph (48,8 / 24,4°); koe-1 (22,1 / 40,6°, 1,36 / 1,48, ×1,84); koe-2 (35,2 / 30,9 / 30,3 / 18,5°, 0,766); the fit (1,4895, −0,004, 0,016, (0,60; 0,89)); 0,671; 1,79; 1,42 / 1,49; nopeus 2,01 (4,47); siirto 41,7° (25,9 / 22,1 / 39,9); öljy 1,47 (0,680 / 1,59); exit ticket 25°, 50°, 1,33. All agree.
- The shorter sentences change no physics. The photo caption "valo taittuu, kun se tulee vedestä ilmaan" leaves out the thin glass wall (C).
- koe-1 locks m1 and m2 and varies alpha; koe-2 locks m1 and alpha and varies m2. The measured keys are in simState.
- Exactly one option is correct in each choice item, and the distractors' feedback is correct physics.
- The tarkistus-3 model answer and criteria match "Näennäinen syvyys" (viewed through the water surface).
- The hash was de45d22a44a4a5be at both the start and the end.
