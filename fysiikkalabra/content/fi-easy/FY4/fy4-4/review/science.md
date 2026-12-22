VERDICT: PASS
CONTENT-HASH: a8f7932ca37bf9b2

## Blocking

## Polish
- assets/sims/fy4/fy4-4/sim.js:1111-1112 — the force-diagram panel title changed from the language string `__('voimakuvio')` to a hard-coded `$\text{Voimakuvio}$`. This is not physics, but it skips the language layer: the screenshots show the localised "Tilanne" and "kuvaajan suoran jyrkkyys", which the code no longer produces. Unless the hard-coding was meant, put `__()` back (the pedagogy and language reviews should confirm).
- review/shots — the screenshots look older than the new drawing (flat cart and track). Take them again so the next review sees the code that is being judged.

## Checked
- The whole packet: course goals and scope, slot, glossary, lesson.md (theory, all four figure captions, worked example, misconception, summary), inquiry.json (every activity), lesson-answers.py, exit-ticket.json, sim-spec.md, the full sim.js, the guardrails and docs/force-diagrams.md.
- `git diff origin/main...HEAD -- sim.js`: only the drawing changed (gradients, wheels, mass blocks, arrow heads on a white edge, the glow on the fitted line, panel shading). `model`, `pos`, `vel`, `findEnd`, `fit`, the controls, the adapter and `simState` did not change.
- Force arrows: each tip still sits at scale × force (the shaft ends at L − 0.8H, the head tip at L). G starts at the centre, N at the bottom face 14 px to one side, F at the side. All arrows are red and filled; v (blue) and a (orange) are drawn beside the cart and never on it.
- Recomputed in one script: worked example a = 1.023 m/s² (with G forgotten, 10.8 m/s²); siirto 7000 N and its three wrong answers (25 200 N, 5.0, 13 734 N); check-2 1.0 m/s² (wrong answers 1.667 and 2.333); check-3 a = 1.67 m/s², N = 11.8 N; kuvaaja points; F_μ/T = 1/3 in kokonaisvoima. All match.
- Sim runs: in exp-3 with the pull to the left the cart stops at 0.75 s and v_x = −0.5 m/s at 1.0 s, so the cart does turn back, as the correct pred-3 option says. With the pull to the right the run ends at 0.754 s (track end). The fastest case, F = 3 N on 0.5 kg, ends at 0.753 s with v = 4.5 m/s, inside the ±5 m/s axis.
- Experiments: each one locks the other three parameters, and `simState` gives sumFx, a, m and v at the set values. The fit is exact (v is linear in t), so the predicted 1.0, 2.0 and −2.0 m/s² appear.
- Predictions and checks: exactly one correct option in each, and every distractor's feedback is right (weight cancelled by N, no force from motion, a ≠ 0 while slowing).
- Force diagrams: nosturi, valitse (the correct option has T > G; each distractor has one error), the example diagram and the solution diagrams agree with the motion; no third-law pair sits on one diagram.
- Hash checked at start and end: unchanged.
