VERDICT: PASS
CONTENT-HASH: c02a94dfa10b53bc

## Blocking

## Polish
- lessons/FY8/fy8-11/lesson-answers.py:113 — the comment says "seitsemäskymmenesosa", but the text now says "noin $1{,}5\,\%$" (12/820 = 1,46 %) — update the comment so it matches the text.
- content/fi/FY8/fy8-11/inquiry.json tarkistus-2 solution — the Järkevyys step cites $185\,\text{MeV}$ (Xe-140 + Sr-94). No step a student sees computes that value — name the reaction or drop the number.
- content/fi/FY8/fy8-11/lesson.md:330 — the Onkalo dates (STUK statement in August 2026, operating licence on 22 October 2026) are after my knowledge cutoff and have no source line, so I could not check them — add a source (valtioneuvosto/Posiva press release).
- content/fi/FY8/fy8-11/inquiry.json hook — "12 000 tonnia hiiltä joka päivä" assumes a coal plant efficiency of 40 % and 29 MJ/kg, but the text does not say so — add "hyötysuhteella noin 40 %" or leave it as an order-of-magnitude figure.

## Checked
- One script with my own formulas: U-235 fission Δm = 0,1860220 u, Q = 173,28 MeV (0,079 % of the mass); D-T 0,0188829 u, 17,59 MeV, 3,52 vs 0,85 MeV per nucleon (ratio 4,2, "noin nelinkertaisesti"); 1 g U-235 gives 2,56·10²¹ nuclei, 8,21·10¹⁰ J and 2,83 t of coal; pysähdys answers 640 and 47 MeV; 0,1 u = 93,15 MeV.
- Figure "sidosenergia": every plotted point recomputed from AME2020 masses (H-2 1,11, He-4 7,07, C-12 7,68, Fe-56 8,79, Kr-92 8,51, Ba-141 8,33, U-235 7,59 MeV). Pixel positions are to scale on both axes; Ni-62 (8,795) justifies "raudan ja nikkelin kohdalla".
- Simulation: I ran the chain from sim.js in Node. Koe 1 at g = 20 gives 39 387 / 934 / 7 and koe 2 gives 1000 / 1437 / 1987 / 3264; these match the predictions' feedback, the johtopäätös and sim-spec. k = 1,2 − 0,008 s. Rod absorption 0,0032 s plus P_f is always 0,48, so the rods remove only would-be fissions (consistent). The model box states its limits (no delayed neutrons, no temperature feedback, generation ≈ 10⁻⁴ s).
- Experiments: each one varies only s (koe 1) or g (koe 2) and locks the other parameters and the series. simState carries k, N and model.
- Ennuste 2: 1000·1,04³⁰ = 3243; ln 1000 / ln 1,04 = 176 generations; the linear distractor gives 2200. Each distractor's feedback is right.
- Etsi virhe: −0,8226429 u gives −766 MeV, and the correct reading gives 173 MeV. Exactly one option is correct.
- Siirto: 500 MW / (17,6 MeV) = 1,773·10²⁰ 1/s. The mistakes 1 773 351 (MeV taken as eV) and 0,156 (200 MeV used) are right, and the fuel used is 1,48 mg/s.
- Tarkista 2: reading 236·0,9 = 212 MeV, and the figure's curve allows up to 236 MeV, inside the 15 % tolerance. Mistakes 0,9 and 106 are right.
- The facts agree with published values: β ≈ 0,65 %, enrichment 3–5 % (natural 0,7 %), PRIS net powers and start years, decay heat 6 % and then 1–2 % after an hour (258 MW for OL3), Cs/Sr ≈ 30 a with 1/1000 in about 300 a, Pu-239 24 100 a, IPCC 12 g/kWh, ITER 500/50 MW with D-T in 2039, plasma 1,5·10⁸ K and the Sun's core 1,5·10⁷ K.
- Consistency: the summary, glossary, exit ticket, keskustelu model answer and tarkistus-3 match the theory. The negative moderator feedback is limited to light-water reactors. The ketju figure (4-2-1, 2-2-2, 1-2-4) matches its k values.
