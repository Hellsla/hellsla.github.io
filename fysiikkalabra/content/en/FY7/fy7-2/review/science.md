VERDICT: PASS
CONTENT-HASH: 621812777b0faf93

## Blocking

## Polish
- lesson.md:332 — (carried over) "In a ring accelerator ... the magnetic field is strengthened" describes the synchrotron, while the Berkeley caption says the cyclotron's field stays the same. Write "in a ring accelerator such as the LHC" or contrast it with the cyclotron.

## Checked
- The change: lang/en.json `sims.fy7-2.nopeus` is now "Playback speed", and the inquiry howto names "*Playback speed*". In shots/fy7-2-sim-390.png and sim-1280.png the control reads "Playback speed" and fits its row next to the select (beside the E slider at 390 px, on its own row at 1280 px). The old clash with the "Speed v = …" slider is gone (earlier Polish item resolved).
- One script recomputed every number with my own formulas and matched lesson-answers.py: F = 3.20e-14 N, r = 5.22 cm, mg = 1.64e-26 N; graph points 10.4 and 20.9 cm (pixels 175.0 and 64.2 agree); worked example 3.324e-26 kg = 20.01 u, Ne-22 at 27.4 cm; me ratio 1837; LHC 1.09e-6 J; kertaus 4.38e5 to 8.75e5 m/s (distractors 1.75e6 and 7.0e6); koe-1 d = 10.44 and 20.89 cm (inside the ±22.4 cm detector); koe-2 forces 24.0 and 48.1 fN; virhe 4.57 and 6.46 cm; siirto 0.2252 T, mistakes 0.159 and 0.00712 T; tarkistus-3 6.22 cm (proton 3.13 cm, q = e gives 12.4 cm); exit ticket 3.0e5 m/s.
- sim.js: the Boris step is algebraically right (v×B with B along z). At v = E/B the E×B balance is an exact fixed point of the scheme, so every particle gives y = 0 in koe-2, as the feedback says. The force arrows are q v × B and qE (upward, + plate at the bottom). SLOW = 1e-7 s matches the model box, and a proton's half-turn takes 1.6 s of animation.
- Experiment setups: koe-1 varies only v (particle, B, direction and E locked); koe-2 varies only the particle at v = E/B. simState gives d, vLoppu, poikkeama, Fm15 and Fs15 at those values.
- Directions: force-dir, circle-path (positive charge, clockwise, B out of the page), spectrometer (E up, B1 and B2 out of the page, ions curve downward) and track-sign (B into the page, path curving down, so negative) all agree with F = q v × B.
- Predictions: exactly one correct option each, and every distractor's feedback names the actual mechanism.
- Conditions are stated: v ≪ c for r = mv/(|q|B), gravity neglected with its ratio given, perpendicular entry, and the LHC called relativistic. Scope stays within FY7's central contents.
- The content hash was 621812777b0faf93 at both the start and the end of the review.
