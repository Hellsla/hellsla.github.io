VERDICT: PASS
CONTENT-HASH: db9c2409ba10732f

## Blocking

## Polish
- lesson-answers.py:1111 — the comment on sp-100 says 70,7 m; the computed value is 70,64 m (the lesson, figure and inquiry correctly say 70,6 m) — change the comment to 70,6.
- lesson-answers.py:1122 — the comment says imp25-60 = 41,8 km/h; the computed value is 40,7 km/h (the inquiry's "noin 41 km/h" is right) — change the comment to 40,7.
- lesson.md:333 — "kitka on $F_\mu = \mu N$" is called liukukitka in the guardrail's words, but the ABS paragraph says that a rolling tyre has lepokitka. Writing "suurin kitka on $\mu N$" (or naming lähtökitka) would keep the terms consistent. This is a C-level simplification and does not block.

## Checked
- Read the whole packet: course, slot, glossary, check results, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js and the guardrails.
- `git diff origin/main -- assets/sims/fy4/fy4-11/sim.js`: only drawing code changed (sky, hills, spruces, verge, road surfaces, cars, arrows, gradient bars, graph styling). `model`, `motion`, `advance`, `simState`, the scales, positions and labels are unchanged. The reaction-time option text uses DECS and is still "1,0 s" on the Finnish page (screenshots sim-1280 and exp-2).
- The wheel rotation (distance on the picture ÷ wheel radius) is rolling without slipping, so the drawing does not contradict the ABS text. Velocity and acceleration are still drawn as thin open-head motion arrows, never as forces. No new misleading element.
- One script recomputed every number: 50/100 km/h → s_r 13,9/27,8 m, s_j 10,7/42,9 m, s_p 24,6/70,6 m (ratio 2,87); 60 km/h with an obstacle at 25 m → 40,7 km/h, 8,3 m of braking left; 40 → 0, 80 → 75,8 km/h; μ = 0,917; icy road 27,4 → 164,6 m (×6).
- Worked example: 44,44 + 27,43 = 71,9 ≈ 72 m; with 1,0 s 49,7 m; the reasonableness check is real.
- Momentum 1042 kg·m/s; forces 10,4 kN / 104 kN (×10, 14 G); statistics 198/476 = 41,6 %.
- siirto 53,46 km/h (14,85 m/s; mistakes 80, 0 and 14,85 are right); check-2 62,96 m (mistakes 46,30, 660, 16,67); check-1 1,96; virhe 138,9 vs 10,7 m; exit ticket 40 m.
- Figure scales: pysahtyminen 6,5 px/m (13,9; 10,7; 27,8; 42,8 m); tormays 13,9 m/s at 0,09–0,10 s; tF 10,5 / 104 kN (to scale as stated).
- Exactly one correct option in each choice item; distractor feedback is right; exp-1/2/3 lock tr, keli and este (and v0 in exp-3) and vary one parameter. simState gives sR, sJ, sP, vImpact and a.
- Conditions stated where used: level road, constant deceleration, air resistance neglected, the momentum change equal only for the same initial and final speed, the peak force above the mean. Scope is within FY4 (kinematics, friction, impulse).
