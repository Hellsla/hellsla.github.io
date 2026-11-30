VERDICT: FAIL
CONTENT-HASH: 30e7ca978d835507

## Blocking
- inquiry.json:253 (aineisto, distractor "The points are not exactly on a line…", feedback) — B: "Measured points always deviate slightly from a line" states as universal what holds only usually; a measured point can lie on the fitted line (guardrails "Fits": *usually*, never an absolute). — "Measured points usually deviate slightly from the line because of measurement uncertainty." (Same fix as fi and fi-easy.)

## Polish
- lesson.md:121 — "The speed of the probe … at the crossing was $v = 15.341\,\text{km/s}$ (NASA/JPL)": the scope note gives this as the JPL mission-status speed, and the Principle step says the probe slowed by about 0.1 km/s over 2018–2026. "At the crossing" is probably the wrong date for this value; the effect on 144.9 AU is under 0.2 AU. — Drop "at the crossing" or cite the mission-status page.
- lesson.md:52 / 57 — "In the examples of this chapter the object moves in the positive direction" comes right after the walker with $v = -2.0$ m/s, and the slope formula is named *average speed* although the text treats the slope as a signed velocity. — Qualify it, or say that the speed is $|v|$ when $v < 0$.
- inquiry.json:249 — the slope is read from two raw points (1.0 s, 5.0 s) instead of the fitted line the task asks for. The fit gives 0.49 m/s and 0.44 m, so the answer is unchanged. — "Read from the fitted line…".

## Checked
- A script compared every number in lesson.md, inquiry.json, exit-ticket.json and the SVGs with the Finnish version, which I recomputed independently. The numbers are identical and none is missing or added.
- inquiry.json matches fi: the same correct option in every choice, the same numeric answers, tolerances and mistakes, and the same experiment initial, locked, vary, min and measure keys.
- sim.js is identical to the one reviewed for fi. It implements s = s0 + vt, and simState gives s and ds for koe-1 and koe-2.
- Worked example: 2922 days → 144.89 AU ≈ 144.9 AU, about 2.17·10¹⁰ km. The model gives 142.6 AU on 15 Feb 2026 against JPL's 143.05 AU from Earth. In February Earth is on the far side from the probe (about +0.6 AU), so the 0.5 AU difference fits the explanation.
- The gravity slowdown of about 0.09 km/s over 8 years is right, so "negligible" holds.
- Terms: speed is |v| and velocity is signed. This matches the glossary.
- The hash was the same at the start and at the end.
