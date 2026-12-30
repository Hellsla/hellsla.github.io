VERDICT: PASS
CONTENT-HASH: a3ff799e03e6c76d

## Blocking

## Polish
- lesson.md:39 — "a frictionless object that starts from rest ... falls straight down" does not exclude air resistance; only the description of the figure below it does (C) — "without friction or air resistance".
- inquiry.json, check-3 `model` — quotes 1.8 m and 0.46 m, which the opening story no longer gives (the numbers are right and follow from v²/(2g)) — add "from h = v²/(2g)", or leave the heights out.

## Checked
- The hash changed during this review (packet e4ea3a374b39d3fd): the diff is one sentence, the hook's text in inquiry.json. I judged the new text: 3.0 to 6.0 m/s gives four times the height, correct. All other files are identical to those reviewed.
- Derivation: h = v²/(2g) for the throw and for the ramp (g sin α, distance times sin α), then mgh = ½mv²; near-Earth, no-friction and "only weight or a spring force does work" conditions are stated.
- Conservative force, zero level and mechanical energy agree across theory, misconception, summary, options and exit ticket; friction gives internal energy, never "heat".
- Recomputed in one script against lesson-answers.py, 29 values, all agree: among them book 8.8, 3.9, 4.9 J; snowboarder 4896 + 16 677 = 21 573 J, 22 kJ; car 50 kJ; transfer 14.16 m (mistakes 183.5, 28.3); graph 0.50 kg (0.25, 2.0).
- Ramp model integrated numerically with my own code: 0.051, 0.204, 0.459 m; steep ramp 0.459 m and 3.00 m/s; friction 0.378 m, 2.41 m/s, 2.91 J.
- Simulation run in the English preview at 8 settings: hmax, vback, Ek0 and Emek match these; mass does not change the height; the largest run (16 J, 4.0 m/s) fits the scale and the ramp.
- Experiments 1–4 each vary one parameter and lock the rest; the measured keys exist at the end of the run; model limits (point mass, no air resistance, μ = 0.10) are stated.
- Choice items: exactly one right option each, distractor numbers and feedback right.
- Figures: hero v/2 at 3/4 h, h : 4h with v : 2v, parabola points 2.0 and 8.0 J, both energy scales and the ball graph match their numbers.
