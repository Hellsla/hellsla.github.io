VERDICT: FAIL
CONTENT-HASH: cd4d1085c4ece586

## Blocking
- inquiry.json:535 (siirto, solution, Järkevyys) — **A, Major.** "auto ehtii jarruttaa vain noin $23\,\text{m}$, alle puolet tarvitsemastaan $41\,\text{m}$:n jarrutusmatkasta" is false: $22{,}78/41{,}15 = 0{,}55$, more than half. The reasoning built on it is also wrong: the speed left depends on the square root of the share of braking distance still needed, so it cannot be read off this share directly. — Fix: "Auto ehtii jarruttaa noin $23\,\text{m}$ eli runsaan puolet tarvitsemastaan $41\,\text{m}$:stä. Nopeuden neliö pienenee samassa suhteessa, joten $v \approx \sqrt{0{,}45}\,v_0 \approx 0{,}67\,v_0 \approx 53\,\text{km/h}$, kuten laskussa."

## Polish
- lesson.md:221 (Hidastuvuus kitkasta) — Minor (C/B borderline). "$F_\mu = \mu N$ … renkaiden ja tien välinen kitkakerroin" comes right after the ABS sentence, which says a rolling tyre has lepokitka. The guardrail keeps $\mu$ for liukukitka and $\mu_0 N$ for lähtökitka. Add a few words: with ABS the limit is lähtökitka $\mu_0 N$; with locked wheels it is liukukitka $\mu N$. Either way $a = \mu g$ with the coefficient that applies.
- inquiry.json `prior` item 2 — Minor. "Kitka … on enintään kitkakertoimen ja tukivoiman tulo" mixes the two kinds of friction. Better: "lepokitka on enintään $\mu_0 N$, liukukitka $\mu N$".
- lessons/FY4/fy4-11/lesson-answers.py:25, :36 — Minor. The comments give "70,7 m" and "41,8 km/h", but the code computes 70,64 m and 40,69 km/h. The lesson uses the correct 70,6 and "noin 41". Fix the comments.

## Checked
- I recomputed every lesson, inquiry and exit-ticket number in one script with my own formulas, and they all match except the item under Blocking: 13,9/10,7/24,6 m and 27,8/42,9/70,6 m (ratio 2,87); 60 km/h with the obstacle at 25 m gives $s_\text{p}$ 32,1 m and 40,7 km/h at impact; on ice the braking distance is 164,6 m against 27,4 m on dry road (×6); worked example 44,44 + 27,43 ≈ 72 m (49,7 m with $t_\text{r}$ 1,0 s); transfer task 53,46 km/h; check-2 62,96 m; check-1 1,96; the error-spotting task's 138,9 m against 10,7 m; impulse 1042 kg·m/s, 10,4 kN and 104 kN (14 × the weight); $\mu$ = 0,917; 41,6 %; exit ticket 40 m.
- Figures: the pysahtyminen bars are to scale at 6,5 px/m (90,3/69,7/180,6/278,7 px). In tormays, 13,9 m/s plots at y = 90,3, and the 0,09 s free-flight time implies a gap of 0,56 m, which is plausible. In tF the two rectangles have equal areas (10,4 kN and 104 kN). The jarrutus force diagram shows only G, N and $F_\mu$, with N equal to G and $F_\mu$ about 0,92 G, and puts v and a in the situation picture only.
- Sim: the impact time and speed from the closed-form model are right. simState gives sR, sJ and sP (exp-1, exp-3), vImpact (exp-2) and a (exp-3). Each experiment locks the other three parameters. The model box states the assumptions and marks the example decelerations as rounded values.
- Every prediction, check and interpret item has exactly one correct option, and each distractor's feedback names the physics behind it. The statistics item warns about the confounder.
- Causality: the road's friction is what stops the car, the passenger keeps moving by Newton's first law, and a longer Δt gives a smaller force for the same Δp. No later-course physics.

## Scores
- 1 Physics and mathematical correctness: **2**. There is one A error in a solution's reasonableness check. Everything else is correct, and the model conditions (level road, constant deceleration, no air resistance) are stated where they are used.
- 6 Experimental reasoning (models and data): **5**. Model values, example data and sourced statistics are labelled as such, the controlled variables are locked, and the statistics' confounder is named.
