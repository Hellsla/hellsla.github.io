VERDICT: PASS
CONTENT-HASH: 9225593630da67d3

## Blocking

## Polish
- lesson.md:163 — $A$ is the fitted count, background removed, in the 10 s window that starts at $t = 0$. Writing "jakson alkaessa" would make that exact.
- inquiry.json:443 (`tarkistus-3` model) — "pudonnut nollaan" → "käytännössä nollaan", so it matches "käytännössä kaikki hajonneet" in the same answer.
- lesson-answers.py `ex-factor` comment says 0,17750; the value is 0,17754, as lesson.md shows. Only the comment is wrong.

## Checked
- Last round's blocking item is fixed: `simulaatio.calc` now says "jokainen vielä hajoamaton ydin … oli se säilynyt kuinka kauan tahansa".
- I recomputed everything in one script with my own formulas. Worked example: (1/2)^2,4938 = 0,17754, so 97,6 MBq. Tc-99m: λ = 3,20·10⁻⁵ 1/s. Etsi virhe: 4,33·10¹⁰ vs 6,24·10¹⁰, 31 %. tarkistus-3: 43 900×, 1459 half-lives, 97,7 % of the Cs left. Ba-137m: 151,9 s vs 153,1 s (−0,8 %). Exit ticket: 1/8. Hook: 740/370/185.
- Pa-234m: my own least-squares fit of the task table gives C = 0,010127 1/s, A = 376,6, B = 5,54, so T½ = 68,4 s. The mistake values are right: 98,7 (1/C), 71,8 (fit without B), 0,0101 (C itself), 69,5 (the literature value, outside the 1 % tolerance).
- I ran the sim's mulberry32 code in Node. koe-1 series 1 gives 1600/792/399/208. koe-2 gives 7, 12, 13, 7, 10. koe-3 gives 792, 800, 783, 815, 805 (0,489–0,509). These match the predictions' feedback, the model answer and lesson-answers.py.
- Sim: the new graphics leave the physics unchanged (τ = −T½/ln 2·ln u, N counts τ > t; the dashed curve is N₀(1/2)^(t/T½)). The T½ and N₀/2 guides sit at the right place in the 1280 px shot. simState gives N and frac. Each experiment locks everything except the parameter it varies. The model box states the limits: no detector, no background, stable daughter.
- Figures: decay-curve pixels hit 1/2, 1/4 and 1/8 exactly. The ydin image has 100/53/29 orange components by pixel count, which fits N = 100/52/28 with one stray each. The Ba points and B line match. The activity graph shows 720 kBq, 5,0 h, 180 kBq at 10 h.
- Every choice item has exactly one correct option, and every distractor's feedback gives the right physics.
- The half-life table matches NuDat 3 after rounding, and the I-131 rounding is explained. Scope: FY8 decay law, λ, A = λN, fitting (TVT).
- Hash 9225593630da67d3 at the start and the end.
