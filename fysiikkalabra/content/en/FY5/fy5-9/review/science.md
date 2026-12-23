VERDICT: FAIL
CONTENT-HASH: 646b597014bf2775

## Blocking
- lesson.md:136 — **B (missing condition).** "The energy of a mass on a spring is the sum of the kinetic energy and the elastic potential energy", with x from the equilibrium position, holds only if the spring is unstretched at equilibrium (horizontal). Line 74 has just extended the oscillator to a hanging spring, stretched by x₀ at equilibrium: there the elastic energy is ½kx₀², not zero, and gravitational potential energy changes too — write "The energy of a mass on a spring on a horizontal surface is …"; optionally add that for a hanging spring ½kx² covers the elastic and gravitational energy together.
- inquiry.json:649 (tarkistus-3) — **B, same condition.** "A body at the end of a spring" gives no orientation, but the model answer and first criterion need zero elastic energy at equilibrium, false for a hanging spring — prompt: "A body attached to a spring oscillates on a frictionless horizontal surface."

## Polish
- inquiry.json (simulaatio, howto) — pendulum arrows are "drawn to the same scale in all settings", but sim.js caps them at 90 px (v above 2.25 m/s, a above 0.70g), reached at 60° in koe-5 — add "very long arrows are shortened".
- lesson.md:186 — a stopwatch time of 8.00 s gives k to three figures, while mittaus puts hand timing at about ±0.2 s (k 23.5–26.0 N/m) — let a motion sensor time it.
- inquiry.json:419 (pohdi) — equal chains do not give child and father exactly equal pendulum lengths (l runs to the centre of mass) — say "almost the same pace".

## Checked
- All lesson and inquiry numbers, hints and mistake values recomputed with own formulas: all agree.
- Large-angle table: 1.0019, 1.0077, 1.0313, 1.0732.
- Simulation run in Chromium at the experiments' values: T, v_max and E match the text; energy drift under 0.01 %.
- Experiments: each isolates its varied parameter; simState gives the measured keys.
- Derivations: circular-motion shadow, vertical spring's net force, mg·s/l; no ω.
- Pendulum force diagram: S = G cos α, components to scale and dashed.
- Spring diagram: F and a towards equilibrium, v greatest at x = 0.
- Energy graph and kuvaaja-k (T = 0.40 s) to scale.
- Choice items: one correct option each, feedback right; exit ticket and summary agree with the theory.
- Damping: energy to internal energy, period almost unchanged.
