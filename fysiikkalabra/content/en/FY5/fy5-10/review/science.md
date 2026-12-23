VERDICT: FAIL
CONTENT-HASH: 0534ac5be9dd2fae

## Blocking
- inquiry.json:377 — **A (error, units)**: the feedback for the mistake 25 states $\tfrac{0.60\,\text{m}}{2.5\,\text{Hz}} = 0.24\,\text{m/s}$ as a true equation. Dividing m by Hz gives m·s, not m/s, so the equation is false, and it hides the unit check that exposes this very mistake (the next feedback uses that check). — Give the real unit, e.g. "You divided the wavelength by the frequency, $\tfrac{0.60\,\text{m}}{2.5\,\text{Hz}} = 0.24\,\text{m}\cdot\text{s}$, but that is not a unit of speed.", and keep the sentence that follows. The comment in lesson-answers.py:59 has the same unit.

## Polish
- inquiry.json:296 — "So a wave carries energy, not matter" lacks the condition that the theory and the Finnish model answer state — add "as in the ideal wave model".
- inquiry.json:122 — the box explains the speed for the rope only, but the tension menu also sets the spring's speed (C; no experiment varies it) — add that the spring uses the same two model speeds.

## Checked
- All numbers recomputed from the task data and compared with lesson-answers.py: 2.0 Hz; 2.0 m/s; example 2.4 m/s, 0.80 m; siirto 4.0 s (mistakes 25, 9); tarkistus-2 2.7 m/s (1.35, 0.833, 5.4); tarkistus-1 1.5 → 0.75 m; exit ticket λ/3. All agree.
- Simulation run on this language's preview page without errors: P 5.0/0 cm (rope), 0/5.0 cm (spring); λ = 4, 2, 1 m at 0.5, 1, 2 Hz with v = 2.0 m/s; low tension v = λf = 1.0 m/s; front at vt.
- sim.js: delay x/v, rest ahead of the front, λ marks on crests and on compressions, shading sign and the new maximum-displacement logic are right.
- Experiments lock everything but the varied key; simState gives every measured key.
- Figures viewed: hero, types, birth (front λ/4 per T/4, source phase right), graphs, valokuva (crests 0.5, 2.0, 3.5 m), four option figures.
- One correct option per choice; apart from the Blocking item, every feedback names the real error.
- Conditions stated in the theory: ideal model, net transport, small amplitude, dispersion, frequency kept at a boundary.
- Solutions: symbols first, rounding justified, checks real. Scope kept: no light, no ω.
