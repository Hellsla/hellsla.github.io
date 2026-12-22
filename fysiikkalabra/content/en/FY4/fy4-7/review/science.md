VERDICT: PASS
CONTENT-HASH: 2f3683a8c7c15c51

## Blocking

## Polish
- inquiry.json simulaatio `howto` — says the bars are "On the right (on a phone, below)", but the wide layout (sim.js `setLayout`, unchanged by this diff; sim-1280 capture) draws them in a band across the top above the ramp; sim-spec.md says "oikealla" as well — write "Above the ramp (on a phone, below it)" in both. This is about the layout only, not the physics.

## Checked
- Read the whole packet: course goals and scope, slot, glossary, lesson.md (all figures and SVG numbers), inquiry.json (every activity), lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails; the diff `origin/main...HEAD -- assets/sims/fy4/fy4-7/sim.js`.
- The diff touches drawing only: wall/floor/ramp gradients, the cart's shadow, rolling wheel spokes (rot = s·L.S / r with r = 5.5·sc, which matches the 11·sc diameter), bar gradients, the panel edge. `model()`, `state()`, the energies, `simState` keys, controls, the adapter and the texts are unchanged.
- The velocity arrow still scales with |v| (Lv = |v|·kv, so the tip marks the length; the old head stuck out 2 px past it), is drawn along the ramp in the direction of motion and is hidden below 0.02 m/s. No new drawing could be read as a force or as energy.
- Recomputed every number in one script with my own formulas: hook 0.459/1.83 m; retrieval 0.46 m and the 0.92/0.31/0.15 distractors; exp-1 0.051/0.204/0.459 m, ratio 9.0, E_k 0.50/2.0/4.5 J; exp-2 0.459 m and 3.0 m/s on both ramps; exp-3 0.378 m, 2.41 m/s, 2.91 J; traffic ×1.96; zero level 8.83/3.92/4.91 J; worked example 4896 + 16 677 = 21 573 J ≈ 22 kJ; Find the error 648 000 → 50 000 J; transfer 9.83 m (mistakes 127, 19.7); check-2 0.50 kg (mistakes 0.25, 2.0); exit ticket ×0.5. All agree.
- Figures: the E_k(v) graph is to scale ((2, 2) and (4, 8) on the curve, end point v = 4.24, E_k = 8.97); the hero's 3/4 h at v/2 is right (E_k falls to 1/4); the pallo-ek capture passes through (2, 1), (4, 4) and (6, 9), giving m = 0.50 kg.
- Experiments: each one locks the other three parameters and varies one; `simState` gives hmax, Ek0, vback and Emek (at the foot, E_mech = E_k).
- Exactly one correct option in pred-1, pred-2, exp-2, exp-3, virhe and check-1; every distractor's feedback names the right physics.
- Conservative force, potential energy only for conservative forces, friction changing energy into internal energy (no "into heat"), negative E_p below the zero level, the condition for g to be constant: all consistent across the theory, summary, glossary and exit ticket.
- The captures of the redrawn sim (1280 and exp-3 at 390) show 2.00 J and 4.50 J for E_k0, which is right.
- Hash checked at the start and the end: unchanged.
