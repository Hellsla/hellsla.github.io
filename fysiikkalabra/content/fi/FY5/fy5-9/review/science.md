VERDICT: PASS
CONTENT-HASH: 2169a94803eae92d

## Blocking

## Polish
- lesson.md:70 and inquiry.json:104 — T = 2π√(m/k) assumes a spring much lighter than the body, and neither the theory nor *Mallin oletukset* says so, although the pendulum's "massattoman langan" is said — add "jousen massa on pieni kappaleen massaan verrattuna".
- lesson.md:3 and inquiry.json:18 — "jokainen keinu … omassa tahdissaan", while the two swings of the hook have equally long chains and in the model swing in the same time — e.g. "Jokainen näistä värähtelee edestakaisin tietyssä tahdissa."
- inquiry.json:153 — the table label "v_max (m/s)" is plain text — "$v_\text{max}$ (m/s)".

## Checked
- Read: the whole packet (lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails) and CLAUDE.md; figures 2–5 and 9 (390 px) and the simulation at 1280 px opened.
- Recomputed: worked example 24,67 N/m; pendulum 2,004 s, g = 9,830 (9,64 and 10,03) m/s²; astronaut 73,76 kg; graph 61,69 N/m; every mistake value; the quick questions.
- Large-angle ratios 1,002, 1,008, 1,031 and 1,073 agree with my own AGM calculation.
- Simulation run in the browser for ten settings: T, v_max and E agree with theory; E_k + E_p stays constant.
- Experiments 1–5 lock everything but the varied parameter; the measured keys exist in simState.
- The derivation from circular motion, the hanging spring and the small-angle pendulum are correct, with their conditions stated.
- Force diagram of the pendulum: G and S only, components dashed, S = G_n at the extreme position, lengths to scale.
- Spring figure: F and a point towards x = 0 at the ends, both zero in the middle, v greatest there; the energy graph is to scale.
- Measurement: resolution, hand-timing uncertainty and scatter are kept apart; the example data is marked as an example.
- Every choice has exactly one correct option; the feedback, exit ticket and summary agree with the theory.
