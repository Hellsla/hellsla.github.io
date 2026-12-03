VERDICT: PASS
CONTENT-HASH: 0c3f449d73f826b7

Full review, round 2: unit.json, unit.md, inquiry.json, teacher.md, sovella/tasks.json, sovella/solutions.md, answers.py, figures.py. The changed s4 b solution was read closely.

## Blocking
None.

## Polish
1. s4 b, rubric `conclusion`: "kun ikkunat ja ilmanvaihto suljetaan, uutta radonia tulee yhtä paljon kuin ennen" adds ventilation, which claim 2 does not mention, and it is stricter than the new model answer. Suggested replacement, matching the solution: "Väite on väärä: radonia tulee maaperästä edelleen, mutta kun ikkunat ovat kiinni, sitä poistuu ilmanvaihdon mukana vähemmän, joten pitoisuus kasvaa. Pitoisuutta pienennetään ilmanvaihdolla ja tiivistämällä rakenteet."
2. s8, Yleisiä virheitä b: "$80 - 18 \cdot 3{,}0$". The linear slope from the read points (0; 80) and (10; 20) is $6{,}0\,\mu\text{Sv/h}$ per cm, not $3{,}0$. Either say where the 3,0 comes from or drop the number.
3. teacher.md: "hajoamislaki ja gammasäteilyn vaimeneminen ovat sama laki" would be more exact as "samanmuotoinen laki" (they are two different processes).

## Checked
1. Every numeric answer was recomputed from the task data with my own formulas in one script, and all agree within tolerance: s1 1,873 pm, 1048 Bq/kg, 0,0681 mSv, 0,327 ng; s2 656,5 nm, 7080 km/s, 101 Mpc, 497,6 nm; s3 least-squares fit gives k = 4,127·10⁻¹⁵ V s, intercept −2,243 V, h = 6,61·10⁻³⁴ J s, f₀ = 5,43·10¹⁴ Hz, residuals ≤ 0,015 V; s5 the fit of ln(N−5) gives 153,1 s (two end points 151 s, no background subtraction 157 s); s6 37,2 %, 1,342·10²⁰ 1/s, 1653 kg, 1,51 kg, 58 580 kg/s, 5,26·10⁶ t; s7 1,537, 1,10 MJ, 9,40 kg, 35 ng; s8 0,1386 1/cm, 6,6 µSv/h, 2,18 mSv, 23,6 cm; s9 72, 117 Mpc, 1,358·10¹⁰ a. Inquiry: aineisto 5,79 mm (the mistakes 4,09 and 6,17 reproduce, and the 6 % Al correction gives 5,5 mm), laser 1,34·10¹⁶ 1/s, X-ray 0,0191 nm, C-14 2701 a (mistakes 10 470 and 3192 reproduce), D–D 3,270 MeV (942,8 reproduces), shielding 16 µSv/h, Cs mass 57,8 ng (115,4, 40,07 and 1,83·10⁻⁶ reproduce), 90 % radius of H 1s 0,14 nm.
2. The points of each part equal the sum of its criteria. Task totals are 15, 15, 20, 15, 15, 15, 15, 13, 13 = 136, as in teacher.md.
3. s4 b new text: (½)^(30/3,8) = 0,42 %, mean life 5,5 d, stack-effect underpressure, removal mainly by ventilation, radon sump. The physics is right.
4. Every choice has exactly one correct option, and each distractor's feedback says why it is wrong. The laws' conditions are stated: one photon to one electron, a large nucleus population, a point source with no attenuation in air, v = cz for small z, Q = cmΔT with no change of state. Energy wording follows P1. The scope stays within FY8 plus the FY2, FY3 and FY6 links.
