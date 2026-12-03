VERDICT: PASS
CONTENT-HASH: a8be852d63722896

## Blocking
None.

## Polish
- s6 d (tasks.json criterion and solution): engine braking is described as "moottorin kitka" only. In a petrol engine with the throttle closed, most of the braking comes from pumping losses (the engine works the air through a nearly closed throttle), and part of the energy leaves with that air. Something like "moottorin kitka ja ilman pumppaaminen moottorin läpi" would be more accurate. The energy argument and the conclusion are right as written (C).
- inquiry `aineisto` mistake value 129.6: 20 000 J : (0,60 kg · 257 K) = 129.7. This is harmless within any mistake tolerance.

## Checked
- Recomputed every number in one script from the task text with my own formulas, and compared them with answers.py and the stated answers. All agree: s1 21.88 GJ, 17.37 h, 82/16/2 %, 2.7 h and 14 h; s2 81.6 K, 1.667 kW, 35.8 %, 33 kg; s3 least-squares k = 0.1326 g/W, r = 2.26 MJ/kg, P_h = 69 W, read-off line 2.256 and 69.9, single run 2.54 (+12–13 %); s5 370.8 and 333.0 kJ/kg; s6 31.5 K, 133.7 K, 40.2 %, 240 s, 7.5 kW and 3 kW; s7 0.222 K/s, 900, 360 s and 358 s; s8 53.88 kJ, 20.11 kJ, 0.1011 kg. In the inquiry: amme, juhlajäät, masto, katko and kouru, and every listed mistake value; lt-5 8.4 kJ, 33.4 kJ and 25 g; aineisto 2083, 4.17 kJ/(kg·K) and 333 kJ/kg; tarkistus-3 17 kJ ≈ 80 K of water.
- The s5 change: the mug, at 21.0 °C at the start and 14.3 °C at the end, gives energy to the ice. Leaving it out makes s too small, so it cannot explain a result that is too large. This is correct, and the solution, the b conclusion criterion, Yleisiä virheitä and teacher.md now say the same thing. The 1 kJ/kg left over would need C ≈ 7 J/K, which fits "muutama J/K" for a styrofoam mug.
- Rubric points add up in every part (s3 = 20, as teacher.md says). Every criterion asks only what its part gives and asks. The significant-figure reasons are sound, including the exact 24 h span.
- Theory: the conditions are stated for Q = cmΔT (no change of state), for a constant-temperature change of state (constant pressure), for ΔU = Q + W (sign convention; no change in kinetic or potential energy), for the expansion formulas (≲100 K; water's 4 °C anomaly) and for P = UAΔT (steady temperatures). Lämpö, sisäenergia and lämpötila are kept apart throughout. "Lämmöksi" does not appear. The kayra heating-curve figure is to scale: 21, 355 and 774 kJ match the axes.
- Predictions: exactly one correct option in each, every distractor is wrong, and each feedback gives the right physics.
- Scope is FY3 heat with FY2 and FY4 energy. Nothing comes from a later course.
