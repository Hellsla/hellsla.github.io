VERDICT: PASS
CONTENT-HASH: 1f52a5b452281342

## Blocking

## Polish
- lesson.md:33 — "The larger the temperature difference … compared with the temperature of the hot source" is the Carnot limit and holds only for absolute temperatures; it also gives the largest share an engine can convert, not the share it actually converts. A student could take Celsius values — add "(in kelvins)" and "at most".
- lesson.md:210 — "A piston machine can repeat its work only if the gas is cooled before the piston is returned": in return method A the gas is cooled as well (Q₂ = Q) and the cycle repeats, but with zero net work — say "can do net work in each cycle only if …".
- lesson.md:54 vs hero aria-label — the theory says the condenser heat goes "to the sea", but the hero shows a lake and a cooling tower. Make them consistent, or say "to a lake or the sea".
- lesson.md:33 vs exp-2 — "Cyclic processes are not calculated in this course", yet the exp-2 question and the conclusion compute W = (p₁ − p₂)ΔV and η for a cycle. That is fine as reading the model, but the sentence could say "not calculated outside the simulation".
- lesson.md "Formula" (ΔU = Q + W) — the guardrail condition (the system's kinetic and potential energy do not change) is not stated. The gas at rest makes it obvious (C), but a short clause would match the guardrail.

## Checked
- I recomputed every number in one script with my own model (monatomic gas, ΔV = 2Q/(5p₁)). Exp-1: ΔV is 1.00/1.50/2.00 l and W is 200/300/400 J at Q = 500/750/1000 J; at Q = 1000 J, ΔU = 600 J. Exp-2: A gives Q₁ = Q₂ = 500 J, W = 0. B gives Q₁ = 650 J, Q₂ = 550 J, W = 100 J, η ≈ 15 %. All match the feedback, the conclusion model answer and the exp-2 choice.
- sim.js implements exactly that model. The B cycle closes, Q₁ − Q₂ = (p₁ − p₂)ΔV, and the net work equals the weight moved from the low shelf to the high one. The energy bars stay within jmax (worst case Q₁ = 1240 J). Particle speed goes as √(pV).
- Experiments: exp-1 locks the return method and varies Qin; exp-2 locks Qin and p₂ and varies the return method. Each sets up the comparison it needs. The simState keys dV, dU, Q1, Q2, W and eta exist, and eta appears only after a completed cycle.
- Retrieval item 250 J, error-spotting item 360 J, check-2 450 J and the exit ticket (100 J; 18 kW and 42 kW) are all correct, and every mistake value (400000, 600, 1000, 450000, 750) matches the error it describes.
- City-design task: 2000, 1250 and 800 MW. The balance checks out: pump 60 MW, 180 MW of heat, 320 + 180 = 500 MW. The distractors 941 and 667 match their feedback.
- Transfer task: 22.5 MW, distractors 31.5 and 2.57. lesson-answers.py gives 2.0 kWh and ε = 3.0.
- Worked example: 38.0 % and 310 MW, 88.0 % and 60 MW. It is solved symbolically first, three significant figures are justified, and the back-pressure mechanism for the lower electricity share is correct.
- Measured the arrow widths in the heat-engine figure (148/89/56 px ≈ 60/36/24) and the heat-pump figure (149/99/49 px ≈ 60/40/20). Both are to scale.
- Exactly one correct option in each choice item. Daniel's "No" gives the wrong reason and its feedback repairs it. Coefficient of performance and efficiency are kept apart, and so are electrical and overall efficiency.
- Scope: W = pΔV, the first law and η stay within FY3. The cycle appears only as the model's reading, as the slot note allows.
