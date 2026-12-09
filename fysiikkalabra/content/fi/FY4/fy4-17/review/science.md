VERDICT: FAIL
CONTENT-HASH: 2763646362cf8b93

## Blocking
- assets/sims/fy4/fy4-17/sim.js:49 — **A.** The run counts as settled once |G − F_noste| < 0,2 % G, and y is frozen there, before equilibrium. I ran the preview in Playwright and got: pine `fracS` 44,9 % with F_noste 4,41 N; ice 91,5 % with F_noste 8,98 N against G 9,00 N; steel in mercury 57,5 % with 76,37 N against 76,52 N. So in Koe 2 the student's own table shows a floating cube whose F_noste ≠ G, which contradicts the conclusion the experiment asks for. — Fix: on settling, put the cube exactly at equilibrium (y = ρ_k L/ρ_n when it floats), or make the tolerance about 1e-5.
- inquiry.json:87, 91, 95, 295, 303, 461, 487, 490 — **A.** The quoted model values (45,0 %, 91,7 %, 57,6 %) do not match what the sim shows now (44,9 / 91,5 / 57,5 %). Also, the model answer (line 490) gives the ice's F_noste and G as 8,99 N, but 0,917 · 9,81 = 9,00 N. — Fix: after the sim fix, check each quoted value against the readout and write 9,00 N.
- lesson.md:66 (figures.py:118, `ydin`) — **A.** The figure says the forces are to scale ("voimat mittakaavassa", "teräskappale"), but the steel column has F_noste/G = 50/100. For steel, ρ_w/ρ_steel = 0,128. — Fix: make F_noste about 13 units, or drop "teräs" and draw a body with ρ ≈ 2000 kg/m³.
- lesson.md:294 (Tiivistelmä) — **B.** "Se ei riipu … syvyydestä" leaves out the condition that the body is fully submerged. Koe 3 itself shows the buoyancy growing while the cube goes under. — Fix: add "kun kappale on kokonaan nesteessä".

## Polish
- inquiry.json:461 — For mercury it says "veden alla on 57,6 %". Write "elohopean pinnan alla".
- inquiry.json:490 — Typo: "uppoasi" should be "upposi".
- exit-ticket.json:7 — Typo: "mikä noston aiheuttaa" should be "nosteen".
- inquiry.json (`simulaatio` model box) — The dynamics ignore the liquid's added mass. This is fine for final states. Consider saying that the motion while settling is only illustrative.

## Checked
- Arkhimedes' law, the pressure-difference mechanism, and the floating ratio V_syrj/V = ρ_k/ρ_n. Conditions are stated in the theory.
- Worked example, recomputed: 6,40·10⁻⁴ m³, 0,640, 6,40 cm. Symbolic first; figure to scale (51/80 px).
- Person in air: 0,886 N against about 690 N. Values for 1,0 dm³ in pysähdy.
- Predictions 1–3 and Kokeet 1–4: one correct option each. Distractor feedback numbers are right (133 N, 4,91 N, 66,7 N).
- Experiments: each locks everything except the varied parameter. `simState` has G, Fn, Fp, Vs, FnS, VsS, fracS and NS at the given initial states (bottom face 15 cm deep: fully submerged).
- Siirto 288 kg, check-2 0,320 dm³, check-3 2,65 / 0,981 / 1,67 N, and their mistake values.
- Force diagrams in `kaava`, `esimerkki`, check-a…d (each distractor has exactly one error, as its `wrong=` says) and `malli-lanka` (T > F_noste, sums to G).
- sim.js: buoyancy from the submerged height, never from ρ_k. Normal force at the bottom; rod force sign; drag only while moving.
- Scope: buoyancy as a force inside FY4 (B 321). Helium balloon under the ceiling: N points down.
- lesson-answers.py numbers agree with the text except the ice weight noted above.
