VERDICT: FAIL
CONTENT-HASH: 5f3bddec7ca117cf

## Blocking
- assets/sims/fy6/fy6-12/sim.js:158, 166 (howto: content/fi-easy/FY6/fy6-12/inquiry.json:108) — A: the blue velocity arrow is cut at the picture's edge (`clampY(py + dir * vl)`), so at wide gaps it shrinks while the particle speeds up. Measured, proton, 500 V, d = 10 cm: at 1280 px the arrow is 64 px at 294 km/s but 37 px on arrival at 309 km/s; at 390 px (scaled units) 43, then 19. At d = 5 cm the same 309 km/s gives 67–68. Experiment 1 suggests 10 cm and has the student record on arrival, where the picture shows a slower proton at 10 cm. The howto now says only "Punaisen nuolen pituus ei ole mittakaavassa", so the blue length reads as meaningful — choose a full length that fits at every d and drop the clamp. The length is also normalised to each run's final speed (electron 13 262 and proton 309 km/s: the same arrow), so say in the howto that it compares speeds only within one run. This defect predates the arrow fix; my earlier report missed it.

## Polish
None.

## Checked
- Previous Blocking fixed: force arrow equally long at start and arrival for all runs driven (d 2.5, 5, 10 cm; proton, electron, alpha; 1280 and 390 px); howto states it.
- Those runs were driven on the Finnish page; sim.js is shared by the languages.
- Sim readings match my own integration: E, t = 161.6/323.2/646.4 ns, 500/500/1000 eV, 309/13 262/220 km/s; E_k + E_p constant.
- Answers, mistakes and estimates of the lesson, inquiry and exit ticket recomputed: 4.806·10⁻¹⁶ J, 3.25·10⁷ m/s, 42.0 km/s, 300 eV, −50 eV; all agree.
- Laws, signs, zero level and conditions (charges at rest, only electric force, v ≪ c); predictions, distractors, model answers: correct.
- Figures 2–5 viewed at 390 px in the Finnish captures only: directions, values and scales right.
- Changed simulation test: the old assertion is kept, one for the force arrow added; nothing tests the velocity arrow. Tests not rerun.
- Lesson text, inquiry and exit ticket read in this language: same values, conditions, signs and correct options as the Finnish.
