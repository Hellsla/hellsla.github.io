# FY8 quality audit 2026-11-30: science, Finnish lessons fy8-3, fy8-9, fy8-14

Reviewer: science (audit, full, round 1). Each lesson was reviewed fresh from its packet: lesson.md, inquiry.json,
exit ticket, exercises.json, solutions.md, answers.py, lesson-answers.py, sim-spec.md and sim.js. Every numeric answer,
mistake value and in-text number was recomputed with my own formulas: three Python scripts, one per lesson, plus node
replays of the two seeded simulations. Content hashes were the same at start and end: fy8-3 `6cec3f9be57d96fd`,
fy8-9 `b2e495e2487ce941`, fy8-14 `b52b55099c190c30`. Severities are those of docs/EDITORIAL_QUALITY_STANDARD.md, with
A/B/C from the physics guardrails. No content file was changed.

## fy8-3 Vetyatomin energiatasot ja Bohrin malli: PASS

I found no Critical or Major findings. These checks reproduced the content:
- All 19 numeric exercise answers, within 0,4 %. Examples: L2-05 fit slope −3289 THz gives E_ion 13,60 eV with an intercept of 822 THz. In L3-04 only m = 3 gives integer upper levels (4,00; 5,00; 6,00).
- The inquiry numbers: siirto 1,040 eV, tarkistus-2 1282 nm, the mistake values 2279 and 820,6 nm.
- The series limits 91,2, 364,7 and 820,6 nm, and Balmer 7→2 and 8→2 at 397 and 389 nm.
- The level figure and the spectrum figure are to scale, as their captions say (n = 3…6 lie within 0,5 px of −13,6/n² eV; 410, 434, 486, 656 and 365 nm sit on the 1,23 px/nm axis).
- The levels-task figure has E₁…E₄ = −8, −5, −3, −2 eV, the values the L2-03 and L2-06 solutions use.

Simulation: absorption takes a photon within 0,03 eV of a level difference (levels up to n = 30), and ionisation gives E_k = hf + E_a. The model box states both conditions. koe-3 at 10,20, 11,00, 12,10 and 14,00 eV gives what the feedback says. All the measured keys are in simState.

Minor findings:
1. **The data in exercises L2-05, L3-04 and L3-05 are not labelled as example data** (dimension 6).
   - L2-05 gives 656,7 / 486,1 / 434,5 / 410,2 nm "±0,5 nm". These match neither the air values nor the vacuum values (656,28 / 656,47 nm).
   - L3-04 says "spektristä mitattiin" for exact model values (1876, 1282, 1094 nm).
   - fy8-9 and fy8-14 mark their data "(esimerkkiaineisto)". Fix: add "(esimerkkiaineisto)" to these three tasks.
2. **lesson.md, Kaava, second pysähdy.** It gives "$E_5 … \approx -0{,}54\,\text{eV}$". The first pysähdy and the exercises use −0,544 eV (three significant figures). Fix: write −0,544 eV.
3. **exercises.json L1-01.** The answer field is −0.85, but the model answer is "−0,850 eV, kolme merkitsevää numeroa". Fix: set the answer to −0.850 (it is the same number, so this is consistency only).

## fy8-9 Hajoamislaki ja puoliintumisaika: PASS

I found no Critical or Major findings. These checks reproduced the content:
- All 24 numeric answers, within 0,5 %. Examples: the worked example 97,65 MBq, L3-03 6,972 %, L3-05 T_eff 3,065 d and T_bio 4,96 d.
- L3-04: a log fit of the late points gives 2,66–2,67 d, inside the 5 % tolerance. The data match 200 MBq (64,4 h) plus 800 MBq (6,0 h).
- L2-05: a log fit of all the net counts gives 150 s, within 6 % of the key 149 s.
- The Pa-234m set: my own least-squares fit of the 21 table points gives C = 0,010127 1/s, T½ = 68,45 s, A = 376,6, B = 5,54. Without B it gives 71,8 s, and 1/C = 98,7 s. These are exactly the solution and the mistake values.
- The node replay of sim.js (mulberry32, seed 1000·sarja + 42) gives 1600/792/399/208, then 7, 12, 13, 7, 10, then fractions 0,489–0,509. These are the numbers that the predictions, the conclusion and sim-spec quote.
- The decay model in the sim (τ = −T½/ln 2 · ln u) is memoryless, as the text says. The model box states its limits: no counter, no background and a stable daughter.

Minor findings:
1. **inquiry.json, sovita solution, Järkevyys.** It halves the net count, "$380 - 5 = 375$ … puolikas $188$", then looks for 188 among the gross table counts (211 at 60 s, 165 at 80 s). That half-mixes the background correction that the chapter teaches (L2-06 is exactly this error). The result barely changes (about 68 s rather than 69 s). Fix: compare with 188 + 5 = 193 pulses.
2. **solutions.md L2-05, Vastaus.** The scatter of the net count is given as "$\sqrt{64} = 8$". The Poisson scatter belongs to the recorded count 72 (√72 ≈ 8,5, plus the background estimate). Fix: write "bruttomäärän $72$ hajonta $\sqrt{72} \approx 8{,}5$". The ±8 % conclusion still holds (about 9 %).

The I-131 half-life of 8,02 d is explained honestly under the table. Am-241 433 a (L2-02) against 432 a in fy8-14 is the kind of small difference P9 keeps, so it is not a finding.

## fy8-14 Säteily lääketieteessä ja teknologiassa: PASS

I found no Critical or Major findings. These checks reproduced the content:
- All 20 numeric answers, within the tolerances. L3-01 gives 15,6 Gy against the key 16 (−2,5 %, inside the 3 % tolerance). L3-04 gives 10,16 mSv.
- The worked example 2^1,845 = 3,59, E = m_ec² = 511,06 keV, f = 1,2355·10²⁰ Hz.
- The siirto 772,0 MBq and its mistakes 116,6, 600 and 304,8 MBq.
- TOF: 0,40 ns gives 6,0 cm, and 0,3 ns gives 4,5 cm ("muutama senttimetri").
- Sterilisation warms water by 5,97 K. Tc-99m has 6,3 % left after 24 h. 3,9/0,26 = 15.
- The half-value thicknesses come from the μ/ρ values listed in lesson-answers. In the Tutki table, the ratios 6,7, 3,1 and 2,2 and the 30 keV transmission 0,045 % agree with them.
- The node replay of the PET sim (seed 73) gives the quoted distances 18,4 / 4,0 / 1,4 / 0 cm at N = 10 / 20 / 50 / 200 and the shares 10 / 5 / 26 / 25,5 %. The distance is already 1,4 cm at N = 30 and 0 at N = 80, so the correct option "kymmeniä" is supported.
- koe-1 locks kohde and ilmaisu, and virhe and osuus exist in simState.

Minor findings:
1. **inquiry.json, tarkistus-3 model answer and criterion 2.** They say "annosnopeus pienenee etäisyyden neliön mukaan" with no condition (B). A patient beside the nurse is not a point source. L2-04 states the assumption ("potilasta voi pitää pistemäisenä lähteenä"). Fix: add "kun etäisyys on suuri lähteen kokoon nähden".
2. **The visible-light energy ratio is given twice with different values** (consistency).
   - lesson.md, Kaava, Annihilaatiofotonin energia: "noin $150\,000$-kertainen näkyvän valon fotoniin verrattuna". That holds only for a 3,3 eV violet photon (511 keV / 3,3 eV = 1,55·10⁵).
   - tarkistus-2 Järkevyys uses 2 eV and gets 2,6·10⁵.
   - Fix: "violetin valon fotoniin" in the lesson, or one stated reference energy in both places.
3. **inquiry.json, Tutki table, last column.** It gives 1,6 % (60 keV) and 3,3 % (100 keV). A student recomputing from the table's own rounded columns gets 2^(−20/3,4) = 1,7 % and 2^(−20/4,1) = 3,4 %. The table values come from the unrounded 3,37 and 4,06 cm. Fix: use 1,7 % and 3,4 %, or add "laskettu pyöristämättömistä arvoista".
4. **Significant figures** (P7: the trailing zeros of a rated value count).
   - In solutions.md L1-02, 600 MBq, 6,01 h and 24,0 h are all given to three figures, yet the answer is 38 MBq, "koska … kahden tai kolmen merkitsevän numeron tarkkuudella".
   - The inquiry siirto gives 770 MBq from 300 MBq.
   - Fix: give 37,7 MBq and 772 MBq. The keys already accept both within tolerance.
5. **solutions.md L2-09.** It says "kolme merkitsevää numeroa kuten luetussa puoliintumisajassa", but the task itself states a reading accuracy of about 5 min, so T½ = 110 min is good to about ±5 %. Fix: give 3,3·10² min and justify two figures.

## Scores

| Lesson | 1 Physics and mathematical correctness | 6 Experimental reasoning (physics: models, uncertainty) |
| --- | --- | --- |
| fy8-3 | **5**: every claim, figure scale, answer and sim outcome reproduced; only notation and consistency nits. | **4**: the fit task is sound (slope read from the fitted line, extrapolation justified), but three data tables are not labelled as example data. |
| fy8-9 | **4**: correct throughout; one uncertainty slip (√64 instead of √72) and one background inconsistency in a reasonableness check. | **4**: excellent fitting with background, honestly labelled simulated data and a reproducible sim; the Poisson-scatter detail in L2-05 is thin. |
| fy8-14 | **4**: correct throughout; one unstated point-source condition (B) and two small internal inconsistencies, nothing taught wrong. | **4**: labelled example data, calibration and log-ratio analysis, and sim limits stated; a table not reproducible from its own rounded columns and two rounding justifications that ignore reading precision. |
