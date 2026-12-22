VERDICT: PASS
CONTENT-HASH: a52fb290348bd74c

## Blocking

## Polish

## Checked
- Read the whole packet: course goals, central contents and FY4 scope notes, slot, glossary terms, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, full sim.js, screenshot list and the physics guardrails.
- `git diff origin/main...HEAD -- assets/sims/fy4/fy4-2/sim.js`: every removed line is drawing (sky, hills, road, cart, arrow, graph glow, present-point marker); `xAt`, `vAt`, `scale`, `vmax`, the sliders' ranges and steps, `restart`/`toTime`, the adapter and `window.simState` keys (v0, a, t, x, v, tmax, running, speed) are unchanged.
- New drawing is faithful to the model: the arrow tip now marks the length exactly (old head overshot by 3 px), v-arrow scaled to the run's max |v|, a-arrow fixed scale as `howto` says; wheels roll without slipping (rotation = x·px/m ÷ radius, clockwise for +x); speed streaks trail opposite to v, length ∝ |v|; ghost carts and graph dots at whole seconds; tangent ±1.2 s with slope v; shaded signed area split exactly at v = 0.
- Decimal sign: `tx` takes `format.decimal` from `fl-strings`, falls back to the Finnish `{,}`; en screenshots (1280 px, exp-2 at 390 px) show `2.0 m/s²`, `0.0 s`, `6.0 m/s` with points.
- Recomputed in one script (scratchpad recompute.py) against lesson-answers.py: hook 1.23 m / 4.91 m, retrieval 2.4 m/s, exp-1 5.0 m (1:3:5), exp-2 v = 2, 0, −2 m/s, x(3 s) = 9.0 m, x(6 s) = 0, exp-3 tangent ends (1.8 s; 1.8 m)–(4.2 s; 16.2 m) match the sim's ±1.2 s tangent, slope 6.0 m/s; quadratic fit A = 4.884, B = 0.126, C = 0.0013, a = 9.77 m/s², single-point 10.4; worked example t = 9.44 s, v = 8.72 m/s, rejected root −25.4 s; error spotting 24 m; transfer 1.875 m/s²; check 2 32 m; check 3 4.9 m / 14.7 m. All agree.
- Experiments: initial states and locks isolate t; simState gives x and v at the recorded times.
- Predictions, experiment choices, checks and exit ticket: exactly one correct option each, distractor feedback physically right (sign of a vs. speed change, a ≠ 0 at turning point).
- Sim boxes (`model`, `calc`, `howto`) still describe the drawn behaviour (adaptive scales, darker negative area, arrow scales); limits (no friction, constant a, point cart) stated.
- Hash a52fb290348bd74c at start and end.
