VERDICT: PASS
CONTENT-HASH: 057780d17806f2d7

## Blocking

## Polish
- lesson-answers.py:26 — the comment for `sp-100` says "70,7 m", but the value is 70.64 m (the lesson says 70.6 m) — make the comment say 70,6.
- lesson-answers.py:37 — the comment for `imp25-60` says "41,8 km/h", but the value is 40.7 km/h (the lesson's "about 41" is right) — make the comment say 40,7.

## Checked
- Read the whole packet and `git diff origin/main` for sim.js. Only drawing code and the reaction-time option labels changed. model(), motion(), advance(), DEC and simState are unchanged.
- I recomputed every number in one script and all of them agree. Stopping distances 24.6 and 70.6 m, ratio 2.87. Collision speeds 40.7 and 75.8 km/h. Icy road 27.4 → 164.6 m. Worked example 71.9 m (1.0 s gives 49.7 m). μ = 0.917. Momentum change 1041.7 kg·m/s, forces 10.4 and 104 kN, about 14 times the passenger's weight. siirto 53.46 km/h, and its listed mistakes. virhe 138.9 and 10.7. check-2 62.96 m, and its listed mistakes. check-1 1.96. Exit ticket 40 m. Statistics share 42 %.
- Figure coordinates: pysahtyminen at 6.5 px/m, bars match the caption. tormays and tF values are drawn at the right heights, and the tF areas are equal. The force diagram has G, N and Fμ, with v and a drawn as motion arrows, not forces.
- Each model's conditions are stated where it is used: horizontal road, constant deceleration, no air resistance, a = μg, mean force against peak force. Newton's first law explains the passenger without a belt, with no fictitious forward force.
- Every choice item has exactly one correct option, and each distractor's feedback names the actual error.
- Experiments 1–3 change only one parameter each and lock the others. The keys they measure (sR, sJ, sP, vImpact, a) exist in simState once the run is done.
- The sim implements the lesson's model. The stopped car's rear sits at d. The English readout shows s_b and "deceleration" (screenshots). The reaction-time values are unchanged, so the experiments' initial tr '1' still matches. DECS is defined before setup runs.
- The lesson stays within FY4's scope and the LOPS safety goal.
