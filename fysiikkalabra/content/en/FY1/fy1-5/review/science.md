VERDICT: PASS
CONTENT-HASH: 28df8dae968b4788

## Blocking

## Polish
- lesson.md:121 (and inquiry.json hook) — "speed … at the crossing was $15.341\,\text{km/s}$": the scope note gives this as JPL's mission-status speed, and the Principle step says the probe has slowed about 0.1 km/s since 2018. The effect is under 0.1 AU. — Drop "at the crossing" or date the JPL value. (Same as fi.)
- lesson.md:52/57 — the slope formula is named *average speed*, while the walker before it has $v<0$. — Optionally add "(the speed is $|v|$ when $v<0$)".
- inquiry.json aineisto, correct-option feedback — the slope is read from two raw points, not from the fitted line the task asks for (guardrail "Fits"). The fit gives 0.49 m/s and 0.44 m, so the answer stands. — "Read from the fitted line …".

## Checked
- The round-1 blocking item is fixed: the aineisto distractor's feedback now says "usually deviate".
- One script compared en with fi. inquiry.json has the same structure: ids, types, correct options, choice counts, numeric answers, tolerances, mistakes, and experiment initial/locked/vary/min/measure keys. Every number in lesson.md, inquiry.json and exit-ticket.json matches fi, and the fi numbers I recomputed myself.
- Worked example: 2922 d, 0.0088602 AU/day, 144.89 ≈ 144.9 AU, and the 2.17·10¹⁰ km conversion are right. The model gives 142.56 AU for 15 Feb 2026, against 143.05 AU from Earth. The ±1 AU Earth offset and the slowdown of about 0.087 km/s are right.
- Predictions 1 and 2, experiments 1 and 2 and the conclusion read correctly in English: they keep position and distance apart, and the model values are called model values.
- Find the error (23 m), transfer (390 m; mistakes 1092 and 270), checks 1–3 (4.0 m; mistakes 7 and 3) and the exit ticket (30 km; 10 m) are right.
- Speed is |v| and velocity is signed, consistent with the glossary. The sim's model box states its limits.
- sim.js and sim-spec are the same as fi (s = s0 + vt; simState gives s and ds).
- The hash was the same at the start and at the end.
