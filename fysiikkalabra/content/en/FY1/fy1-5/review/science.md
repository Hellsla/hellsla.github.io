VERDICT: FAIL
CONTENT-HASH: 30e7ca978d835507

## Blocking
- inquiry.json:253 (aineisto, distractor "The points are not exactly on a line…", feedback) — B: "Measured points always deviate slightly from a line" states as universal what holds only usually; a point can lie on the fitted line (guardrails "Fits"). — "Measured points usually deviate slightly from the line because of measurement uncertainty." (Same as fi and fi-easy.)

## Polish
- lesson.md:121 — "speed … at the crossing was $15.341\,\text{km/s}$": the scope note gives this as the JPL mission-status speed, and the Principle step says the probe slowed by about 0.1 km/s over 2018–2026. "At the crossing" is probably the wrong date for this value. — Drop it or cite the mission-status page.
- lesson.md:52/57 — "In the examples of this chapter … positive direction" comes right after the walker with $v = -2.0$ m/s, and the slope formula is named *average speed* while the text treats the slope as a signed velocity. — Qualify it.
- inquiry.json:249 — the slope is read from two raw points, not from the fitted line. The fit gives 0.49 m/s and 0.44 m, so the answer is unchanged.

## Checked
- A script compared every number in lesson.md, inquiry.json, exit-ticket.json and the SVGs with the Finnish version, which I recomputed independently. They are identical.
- inquiry.json matches fi: the same correct options, numeric answers, tolerances, mistakes, and experiment initial, locked, vary, min and measure keys.
- sim.js is identical to fi's (s = s0 + vt; simState gives s and ds).
- Worked example: 2922 days → 144.89 AU ≈ 144.9 AU. Feb 2026: 142.6 AU vs JPL 143.05 AU from Earth. Earth is on the far side then (about +0.6 AU), which fits the explanation. The slowdown of about 0.09 km/s is right.
- Speed is |v| and velocity is signed, as in the glossary.
- The hash was the same at the start and at the end.
