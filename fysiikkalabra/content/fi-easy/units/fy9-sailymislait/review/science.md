VERDICT: PASS
CONTENT-HASH: e32d0edc57e6f185

Full review, round 1 (fi-easy): unit.md, unit.json, inquiry.json, teacher.md, Sovella s1–s8 (tasks, solutions, rubrics, answers.py, figures.py).

## Blocking
None.

## Polish
- s6 b criterion and solution: "maan voiman ja painon impulssi on pieni" sits next to c, where the ground force is about 0,92 MN (20 × weight). This is the standard idealisation (C), but one clause saying why would help: the collision is much shorter than the 18 mm penetration.
- s3 d and unit.md "a = μg, kun renkaat ovat juuri lukkiutumassa": at the lock-up limit this μ is the lepokitkakerroin (lähtökitka) in the guardrail's terms. Nothing is wrong, but it is unnamed.
- Inquiry `aineisto`, Vastaus: the reason given for two significant figures ("kahden lähes yhtä suuren energian erotus") does not fit 0,0346 J against 0,0202 J. Use the 3-figure data, or a different reason.
- teacher.md: "liike-energiasta katoaa" and s5 b "katosi noin puolet liike-energiasta": better "muuttui muiksi energiamuodoiksi", in line with the energy guardrail. teacher.md's ice extra (≈19 m reaction distance) uses $t_\text{r} \approx 0{,}86\,\text{s}$ without saying so.
- s6 d rubric "järkäleen energiaksi" → "järkäleen sisäenergiaksi", as the solution says.

## Checked
- One script recomputed every number of the unit from the task data with my own formulas. Hook: 0,80 m/s, 41→20 kJ. Aineisto: Δp ≈ −1,7/−0,06/−1,4 %, ΔE_k 1,7/25,1/41,66 %, and the 58,34, 1,39 and 65,0 mistakes. Märkä tie 22+31 / 22+62 m. Pyöräilijä 13,48 (and 20,99, 26,45, 181,8). Pienvesivoimala 3,302 MW (and 3,752, 4,264, 0,3366). Turvavyö 6,481 kN. Taklaus 1,182 m/s, 2446→119 J. Tarkistus-2 53,56 % (and 7,11). Teacher's ice case 252 m.
- s1 26,58 m/s; −19,73 kJ; 48,13 N; 768,8 N vs 804,4 N. s2 μ 0,01015; 0,57 m/s; E_k ratio 0,852; 1,632 m; 28,9 m. s3 s_p/v₀ table; least squares t_r 0,864 s, a 6,256 m/s² (a quadratic fit gives 0,854 s and 6,22 m/s², inside the rubric ranges); line points (10; 1,66) and (25; 2,86); μ 0,637; 85,6 m. s4 3,375; 9,54 and 12,7 MW; 88 kJ/m³. s5 −11,9/−6,32/−3,7/−2,9 %; 54 % of E_k lost; 0,011 m/s². s6 3,431; 2,611; 4926 J (24 %); 915,9 kN; 7,14 K. s7 2,039 m; −15 J; 2,5 N; α 19,9°; μ 0,135; 5,0 and 6,325 m/s (−21 %); 5,0 m/s at 3,0 kg. s8 5,4 N s; 12,56 m/s; 33,9 J; 8,04 m; −6,49 J; 0,998 N; 19 %.
- Borrowed figures (catalog): palkit-asteikko 40/25 J, tarkistus-kolmio 900 N/12 ms with grid 100 N × 2 ms, pysaytys 80 N/0,039 s and 20 N/0,157 s with equal 2,0 N s. Figure *tormays* is to scale (arrows 160/80 px, bars 160/160/160/80).
- Laws and conditions: momentum conservation is justified every time; energy goes to internal energy, never "lämmöksi" (the s5 group's wrong claim is a described misconception); the wind v³ law holds below rated power at constant η; no later-course physics.
- Exactly one correct option in each of the 10 choice items, and every distractor's feedback is right. Rubric points add up: 6 × 15 + 20 + 14 = 124, as teacher.md says. Every criterion asks only what its part gives. The alternative methods (kinematics, F = ma, the weight term left out, counting squares) are accepted. All data are labelled as invented.
