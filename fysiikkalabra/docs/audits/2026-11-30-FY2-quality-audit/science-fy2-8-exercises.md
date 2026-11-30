VERDICT: PASS
CONTENT-HASH: 3abf4d8724bef942

(Audit, full science review of the exercise set, round 1. Existing PASS report untouched.)

## Blocking
(none)

## Polish
- [Minor, data labelling] Several tasks give real fuel factors with no named source: exercises.json `fy2-8-L1-09` ("päästökerroin on $55\,\text{g/MJ}$"), `fy2-8-L2-04` and `fy2-8-L3-01` ("$69\,\text{g/MJ}$"), and `fy2-8-L3-03` ("$74\,\text{g/MJ}$", "$36\,\text{MJ/}\textsf{l}$"). The FY2 scope note says emission factors are "real values with a named source … and year". The sources exist, but only in comments: answers.py names "Tilastokeskus 2024" and "IPCC 2006 default values", and `docs/mafy-arvot.tsv` says the 55 g/MJ needs one. The lesson's own `tarkistus-2` already names its source ("IPCC:n oletusarvo"). Fix: add "(Tilastokeskus 2024)" or "(IPCC:n oletusarvo)" in each task text.
- [Minor, data] Fingrid readings in `fy2-8-L2-10` and `fy2-8-L2-11` do not balance:
  - `fy2-8-L2-10`: production $11\,341\,\text{MW}$ plus import $210\,\text{MW}$ is $52\,\text{MW}$ short of consumption $11\,603\,\text{MW}$.
  - `fy2-8-L2-11`: at 08:00, 12 570 − 11 406 = 1164 MW, but the table gives +1124 MW of export; at 10:00 the difference is 25 MW.

  None of the answers depends on this. But L2-10 d) asks the student to use exactly these figures, so a careful student will notice. Fix: add one sentence to the data caption or the solution: the page's readings are separate, rounded measurements and need not add up exactly.

## Checked
- Recomputed all 22 numeric answers in one script with my own formulas and compared them with answers.py and the stated answers. All agree, and every unrounded value lies inside its tolerance. Includes L2-03 24 490 → 24 000 kWh, L3-01 736 → 740 g/kWh, L3-03 4,14, L3-05 52,7 % (c: 9,2 pp), L3-06 −76,7 %.
- L1-09: MAFY maakaasu $H = 47\,\text{MJ/kg}$ (verified row in `docs/mafy-arvot.tsv`). fy2-5's rounded 48 MJ/kg gives 5,28 kg, still inside ±4 %. 2,6 kg CO₂ per kg of gas is plausible (methane alone gives 2,75).
- The NOAA Mauna Loa annual means (2005/2010/2015/2020 and 1960/1980/2000/2020) round correctly. The L3-04 slopes are 1,1/1,55/2,2 ppm/a; the 2040 forecasts are 458 and 446 ppm. The conclusion about accelerating growth is right.
- L2-10/L2-11/L3-06: ratios, shares and per-1000 MW slopes recomputed (16,7; 49,1 %; 59,7/53,4/50,7 %; 4,2 and 1,6 g/kWh). The explanations (instant vs annual, lifecycle vs direct, import share 1,8 % → < 0,3 g/kWh) are sound and hedged.
- L2-08: the 100 kt difference is far above the combined uncertainty. Each distractor names a real reasoning error.
- L1-06/L1-07 choice items: exactly one correct option each. The 33 K is worded as an illustration. The weather/climate definition (30-year normal) is correct.
- Solutions: every one is symbolic first, with conversions shown (GWh → kWh, g → t). The figure readings in L1-05/L2-09 match the to-scale emissions chart. The sig-fig reasons are consistent with NOTES §2.
- FY2 scope is kept: no FY3 quantities. "hukkalämpö" is used correctly.

## Scores
1 Physics and mathematical correctness: 4 · 6 (physics: models, data labelling, uncertainty): 4
