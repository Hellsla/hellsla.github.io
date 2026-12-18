VERDICT: PASS
CONTENT-HASH: 2342bb2baf92f0e1

## Blocking

## Polish
- lessons/FY3/fy3-14/sim.js:942 — the floating cubes sit 60 % above the waterline (`wTop - side * 0.6`); real ice floats about 90 % submerged. This is pre-existing and not touched by this diff (C: an icon, not a model), but the new waterline tint draws attention to it — lower the cubes to about `wTop - side * 0.1` next time the drawing changes.
- inquiry.json `simulaatio.howto` — "Lopputila kertoo neljästä tapauksesta yhden" says the readout names the case, but the readout shows only T, the ice left and the three heats (sim-spec.md also asks for a one-line case explanation). Either add the line or reword howto to say that the student reads the case from those values. This is not new in this round.

## Checked
- Diff against origin/main: only drawing helpers changed (backdrop, shadow, foam vessel, liner, cube gradient and waterline tint, arrow, gloss, chart card). `solve`, `stateAt`, `Qend`, `simState`, constants, τ, T_END, SCALES and every `lab()` text are unchanged.
- I recomputed with my own formulas, in one script: lesson.md figures (25,1 / 2,1 / 33,4 / 35,5 kJ; 75,3 g melted, 24,7 g ice left; Tv limit 26,57 °C; T(80 °C) = 40,07 °C, plotted at y = 69,6), worked example (Q_v = 25 140 J, Q_j = 17 540 J, T = 6,05 °C, energy balance 18,8 kJ, about 19 °C without fusion, 2/3), misconception box (15 °C, 24,7 g).
- inquiry.json: ennuste-1 (24,7 g, 0 °C), ennuste-2 (5,9 g / 18,5 g, a difference of 12,6 g, 31,4 kJ, 81,5 g melted), koe-1 answer 26,6 and model answer (62,4 g, 10,1 °C), koe-2 answer 12,6 g, virhe (−25,6 °C, 2933 J/K, 0,225 kg), siirto 39,9 g with mistakes 43,9 and 438 (437,5), tarkistus-2 40 °C with mistakes 56 and 35, exit ticket 66,8 kJ, 4,19 kJ and 12,5 g. All correct.
- Boundary cases follow the guardrails: ≥ for all ice melting with T = 0 °C at equality; case 3 (part of the water freezes) and case 4 (everything freezes, T < 0 °C) are both kept.
- Sim physics: Qend is right for all four cases. At the end of case 1 the mixed thermometer reading (mW·TW + mI·Tmelt)/M equals Tf exactly. Case 4 ends with the ice at Tf. Each side's state follows its sequence, so liquid water is never shown below 0 °C.
- Captures extra-2, -6 and -7: the "sulaa" capture (8,4 °C, 56 g) matches q = 14,6 kJ. The heat arrows point from the water into the ice. A frozen block is drawn as ice when no water is left. The pale dashed bar parts mark the heat the water does not give off.
- Experiments isolate their varied parameter (koe-1: TW0; koe-2: TI0), and simState gives Tf and iceLeftG.
- Model box: insulated vessel, constants, illustrative τ = 1,8 s. Its limits are stated.
- Content hash was the same at the start and the end.
