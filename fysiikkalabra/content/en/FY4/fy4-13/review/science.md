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
- The hash changed during the review (ada942d2eea552d4 → 7917452b87047a46). Compared with the packet, only three wrong-option feedbacks of "Find the error" changed; the new texts are right.
- Recomputed by solving the two equations numerically: example 2.80 m/s², 4.20 N, net 1.68 N; exp-1 T 2.45, 3.27, 3.68 N; exp-2 3.68 N, net 0.736 N; data task 3.27 N; transfer 0.307 kg; check-1 3.27 m/s²; check-2 3.36 N; check-3 3.27 m/s², 5.23 N; mistake values too. All agree.
- Simulation run in the English preview at all 32 settings: a, T and both net forces match my values; s = ½at² during the run, which stops at 0.60 m.
- Experiments lock the situation and m₂ and vary only m₁; simState gives every measured key.
- Conditions stated: light inextensible string, light frictionless fixed pulley, no table friction or air resistance.
- T₁ = T₂ is explained by the string and pulley, not the third law; reaction forces are right.
- Atwood figure measured: T₁ = T₂, lengths fit 0.30 and 0.60 kg. Worked-example and sledge figures are to scale; F only on the front sledge.
- "Find the error" figure: N = G₁, G₂ half of G₁; the only error is G₂ on the cart.
- Every choice has exactly one right option; exit ticket, summary and theory agree.
