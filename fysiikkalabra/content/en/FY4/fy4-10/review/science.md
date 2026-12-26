VERDICT: PASS
CONTENT-HASH: a2686df7d4229bd3

## Blocking

## Polish
- inquiry.json:103 (pred-2, feedback of "The carts are pushed apart by the spring") — "The spring buffer shares momentum" uses another word for the part called "spring bumper" everywhere else in the lesson and the simulation — write "spring bumper".

## Checked
- Recomputed with my own formulas: impulse 0.30 kg·m/s; worked example 1.14 m/s, 38.25 → 32.49 kJ (15 %); error task 0.025 and 0.475 m/s; boat 1.0 m/s (mistakes 0.706, 5.76); check 2 0.15 m/s (0.60, 0.20). All agree with the text.
- model.js against closed-form results for m2 = 0.20, 0.40, 0.60 kg: tape 0.40, 0.30, 0.24 m/s; elastic (0.20, 0.80), (0, 0.60), (-0.12, 0.48) m/s; explosion (-0.63, 1.26), (-0.77, 0.77), (-0.85, 0.57) m/s. The feedback numbers match.
- Sweep of masses and velocities over the three collision types: total momentum and Ek + Ep + Eint stay at their starting values within 3e-6.
- The English preview in the browser: simState u1, u2, pJ and EkJ give the measured values in all four situations; the velocity sliders are disabled in the explosion.
- Experiments 1–3 vary only m2; type, m1 and (in the collisions) both velocities are locked.
- The condition of the conservation law (external forces sum to zero or negligible impulse) is in the theory, formula, summary, worked example and exit ticket.
- Third-law reasoning, internal and external forces, and the brief drop of Ek in an elastic collision are right.
- Each choice has exactly one correct option; the feedback of every distractor gives the right physical reason.
- Figures: the F and −F arrows are equal; in the tape figure the velocity arrow halves and p stays; momenta in the three-event figure are consistent; the option arrows of prediction 2 match their texts.
- Scope: one-dimensional only; symbolic solution before substitution; rounding justified.
