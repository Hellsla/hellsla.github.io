VERDICT: PASS
CONTENT-HASH: 7917452b87047a46

## Blocking

## Polish
- lesson.md:14, pics/fy4/fy4-13-tilanne.webp — measured in viewBox units, G₁ : G₂ : T is 58 : 39 : 20; for 1.0 kg and 0.50 kg (figures.py) G₂ should be 29. By length the cart has a ≈ 0.35g but the mass a ≈ 0.49g. Order and directions are right and no scale is claimed — shorten G₂ to about 29 units.
- inquiry.json:113 — the diagrams and readings "are visible at once, also before starting" and show T < m₂g, while lesson.md says a cart held still has T = m₂g — say that they describe the bodies after release.
- inquiry.json:428 — "the net force is the weight minus the tension" fits only the heavier body; the lighter one's is the tension minus the weight, upwards — name both.
- inquiry.json:498 — "The string is light and the pulley frictionless, so T₁ = T₂" leaves out that the pulley is light (the prompt states it) — "the pulley light and frictionless".
- lesson.md:293 — "act on different bodies but belong to different interactions" — "and belong".

## Checked
- Delta round with an empty diff: the content hash equals the version this review already passed (7917452b87047a46, same at start and end). The polish items above are carried from that report; none is new.
- Re-read the last edit (three wrong-option feedbacks of "Find the error"): N = G₁ without vertical acceleration, velocity is not a force, friction neglected. All right, and exactly one option is correct.
- Recomputed again with my own formulas: example 2.80 m/s², 4.20 N, net 1.68 N; exp-1 T 2.45, 3.27, 3.68 N; equal-ratio pulley cases 3.27 m/s², T 5.23 N for 0.40 and 0.80 kg. They agree with lesson-answers.py.
- Not repeated this round, passed at this same hash earlier: simulation at 32 settings, experiment set-ups, figure measurements, stated conditions, third-law reasoning, exit ticket.
