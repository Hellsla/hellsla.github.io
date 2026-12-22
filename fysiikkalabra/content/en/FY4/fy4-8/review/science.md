VERDICT: PASS
CONTENT-HASH: 10526e62df0ad89a

## Blocking

## Polish
- assets/sims/fy4/fy4-8/sim.js:1070-1072 — the new background hills reach about 2–4 m above the ground line, in the band of the 5 m tick and the low supports. They are pale and lie behind the track, so they do not mislead, but a student could take the hill line as a height reference. Optional: keep them below about 1.5 m, or paler still.

## Checked
- Read the whole packet: course goals and scope, the slot, glossary, inquiry brief, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the guardrails and the report rules.
- `git diff origin/main...HEAD -- assets/sims/fy4/fy4-8/sim.js`: only drawing changed (sky and grass gradients, hills, supports, rail shading, riders, wheels, the arrow drawn with canvas paths, bar gradients, the panel edge). `geo`, `rampLen`, `step` (RK4, 2 ms), `restart`, `P`, the controls, the adapter and `simState` are unchanged.
- Bars: `bar()` keeps the lengths Ep·k, Ek·k, Em·k and min(−W·k, bot−zero) on one scale. A bar under 0.5 px is skipped, so a zero value still shows as zero. W still points down from the zero line, and the zero line is now drawn over the bars' feet.
- Velocity arrow: the length is still ∝ |v| (minimum 10 px) and points along the tangent G.ang from above the car. The head length is min(10U, 0.75 Lv), so a short arrow is not all head.
- Car geometry: still drawn at (X(G.x), Y(G.y)) and rotated by −G.ang, so it sits on the computed track point.
- One script recomputed every number with my own energy model (h2 solved by bisection from mgh1 − F·s = mgh2), next to lesson-answers.py: v_bottom 14.0 m/s for 400 and 800 kg and on the straight track (sim 14.01), h2 8.79 / 7.66 m, s 47.4 / 45.9 m, ΔE_mech −4.74 / −9.19 kJ = −F·s, E_mech 39.2 → 30.1 kJ, cart 6.0 m/s.
- The same script: worked example W = −645.44 J ≈ −6.5·10² J, frictionless 9.90 m/s, 41 %, 27 N against a weight of 314 N; Find the error 4.2 / 6.4 / 5.4 m/s; transfer task 4.852 m/s (17 km/h) and its mistakes 23.544 / 3.431 / 11.772; check 2 14.69 m/s (53 km/h) and its mistakes 18.79 / 11.72 / 215.82.
- In inquiry.json each choice has exactly one correct option, every distractor's feedback says why it is wrong, and the experiments lock h1/F/rata, h1/m/rata and h1/m/F. The keys vpohja, h2, s and dEm exist in simState.
- Screenshots fy4-8-sim-1280.png and fy4-8-exp-exp-2-390-1.png: the layout and the bars are readable and the scale is consistent.
- Hash at the start and at the end: 10526e62df0ad89a.
