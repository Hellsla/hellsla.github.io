VERDICT: PASS
CONTENT-HASH: a3ff799e03e6c76d

## Blocking

## Polish
- content/en/FY4/fy4-7/lesson.md:78 — The E_k derivation is one paragraph of about 170 words with many inline fractions. — Split it at "On a frictionless ramp" and give h = v²/2g its own display row.
- content/en/FY4/fy4-7/lesson.md:20 — The square-of-the-speed paragraph is about 135 words. — Start a new paragraph at "At double the speed".
- lang/en.json:436 — The simulation's box "Assumptions of the model and explanation" holds a colour legend and sits above the standard box "Assumptions of the model". — Rename it (e.g. "Colours and arrows") or move the legend into "How to use".
- assets/sims/fy4/fy4-7/sim.js — At 390 px the h_max label is crowded against the cart and the angle label (capture sim-t50-390). — Place it near the h axis, above the dashed line.
- content/en/FY4/fy4-7/inquiry.json (pr-nousu) — The correct feedback hands over h = v²/2g just before prediction 1, which makes the triple-speed question mostly substitution. — Drop "Keep the result in mind: next you predict how a cart climbs a ramp."

## Checked
- The previous blocking finding is fixed: the hook no longer states the 0.46 m that the retrieval item asks.
- Slot goals are covered (E_k, E_p, mechanical energy, spring potential energy, conservative forces); the prerequisites suffice.
- The opening question is answered in the theory, the reflection and the explanation check.
- Both predictions can be refuted; speed, ramp, friction and mass are varied one at a time.
- Simulation run in the preview (gentle, steep, friction, 1 and 2 kg): the values match the feedback and model answers, with no page errors.
- Option feedback names the misconception and gives a reason.
- The worked example is staged, one step per stage.
- Theory figures sit beside their paragraphs; the graph check needs its figure, and the theory graph (another mass) does not give the answer away.
- The exit ticket tests the zero level and the square of the speed.
- Simulation controls and readout are usable at 390 and 1280 px; the workload fits one lesson.
