VERDICT: PASS
CONTENT-HASH: a31c18f7436e176c

## Blocking
- none

## Polish
- assets/sims/fy6/fy6-12/sim.js:1011 — the comment says "E_p green", but the bar is drawn in ink (INKC) — change it to "E_p ink".
- lessons/FY6/fy6-12/lesson-answers.py:788 — the comment says the kertaus item has no numbers, but it is the numeric W = Fs item (line 825) — delete the comment.
- lesson.md:111 (kentta aria-label) — "attached to the positive plate": an attached charge cannot travel — write "at the positive plate".

## Checked
- Sim diff HEAD~1: only the drawing changed (gradients, glow, trail halo, arrow head). model(), advance(), the readout, the simState keys and values, and the adapter are identical. F points down for +q and up for the electron (1280 px capture).
- Sim physics: arrival is solved exactly, so E_k = |q|U. The electron's E_p = −eEy; the 40× slow-motion ratio is right. The keys E, tns, EkeV, EpeV and vkms exist.
- koe-1 locks U and the particle and varies d; koe-2 locks U and d and varies the particle. The initial values lie on the slider steps.
- I recomputed everything in one script; it agrees with lesson-answers.py: 5000 V/m; 4.806e-16 J and 3.248e7 m/s (10.8 % of c); koe-1 20 000/10 000/5000 V/m, 161.6/323.2/646.3 ns, 500 eV; koe-2 309/13 262/220 km/s, a ratio of 43 and 1000 eV for the alpha; xenon 42.0 km/s (mistakes 1.33/29.7/41 996); 300 eV; 4.8e-17 J; −50 eV; 1.0e-7 J; gravity ratios 4.9e10 and ≥4.9e9.
- Model conditions are stated: only the electric force, from rest, uniform field, gravity left out, v < 7 % c, vacuum, model values.
- Signs and causality: E_p = qV; each charge moves from rest toward lower E_p; W_AB = q(V_A − V_B) does not depend on the path or the zero level.
- Scale figures: equipotential lines 1.0 cm / 50 V apart; the V(x) slope triangle and the energy bars sit on the right pixels.
- Exactly one correct option per item, and every distractor's feedback is right. The model answers match the theory.
- Captions (lightning heat wording as the guardrail requires, plasma ball, aurora) are sound; scope is within FY6.
