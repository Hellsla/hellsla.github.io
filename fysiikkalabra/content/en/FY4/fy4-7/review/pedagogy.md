VERDICT: FAIL
CONTENT-HASH: e4ea3a374b39d3fd

## Blocking
- content/en/FY4/fy4-7/inquiry.json (hook, pr-nousu) — The retrieval answer is on screen before the student acts. The hook says that at 3.0 m/s the skateboarder "rises to a height of about 0.46 m", and the question directly below asks how high she rises when leaving upwards at 3.0 m/s, with 0.46 m as an option (capture stage-herata-390). The student can just copy it. — Give the retrieval item another speed, e.g. 4.0 m/s: correct 0.82 m; distractors 1.6 m (v²/g), 0.41 m (the number v/g) and 0.20 m (v/2g). Update all four feedbacks (time of rise 0.41 s) and lesson-answers.py, and make the same change in every language.

## Polish
- content/en/FY4/fy4-7/lesson.md:78 — The E_k derivation is one paragraph of well over 120 words with many inline fractions. — Split it at "On a frictionless ramp" and put h = v²/2g on its own display row.
- content/en/FY4/fy4-7/lesson.md:20 — "Kinetic energy grows with the square of the speed" opens with a paragraph of about 135 words. — Start a new paragraph at "At double the speed".
- lang/en.json sims.fy4-7 — The simulation has its own box "Assumptions of the model and explanation", which holds only a colour legend, directly above the standard box "Assumptions of the model". — Rename it (e.g. "Colours and arrows") or move the legend into "How to use".
- assets/sims/fy4/fy4-7/sim.js — At 390 px the h_max label is drawn over the cart and crowds the angle label (capture sim-t50-390). — Place the label near the h axis, above the dashed line.

## Checked
- The slot goals are covered: E_k, E_p, mechanical energy, spring potential energy and conservative forces; prerequisites are enough.
- The opening question is answered in the theory, the reflection and the explanation task.
- Both predictions can be refuted by their experiments; speed, ramp, friction and mass are varied one at a time.
- Option feedback names the misconception and repairs it with a reason.
- The worked example has seven stages, one step each.
- Theory figures sit beside their paragraphs and are legible at 390 and 1280 px.
- The graph task needs its figure, the grid point is readable, and the theory graph (another mass) does not give the answer away.
- The exit ticket tests zero level and the square of the speed.
- The workload fits one lesson; the simulation controls and readout are usable at 390 px.
