VERDICT: PASS
CONTENT-HASH: 2e28ff7a0d878d83

## Blocking

## Polish
- lessons/FY8/fy8-14/lesson-answers.py:898 — the comment still says "772,0 MBq -> 770 MBq", but the answer is now 772 MBq with three significant figures — change the comment to "-> 772 MBq".
- lesson.md:124 — "…vai ytimen siirtymässä tai hiukkasen ja antihiukkasen annihilaatiossa" is correct, but the run of "tai … vai … tai" is hard to parse — e.g. "röntgenfotoni syntyy elektronien jarrutuksessa tai sisäkuoren siirtymässä, gammafotoni ytimen siirtymässä tai annihilaatiossa".
- lesson.md:335 — "noin 150 000-kertainen näkyvän valon fotoniin" holds only against the most energetic visible photon (3,3 eV); against all visible light it is 150 000–310 000 times — add "violetin" or "satojatuhansia kertoja".
- sim-spec.md — seed 73 is called a typical random order, yet at N = 10 it gives 18 cm against a median of 4,2 cm over 100 seeds (it is typical from N = 20 on). The feedback already says that small N varies by chance, so this is not a finding against the lesson.

## Checked
- Round-1 fixes: siirto 300·2^(150/110) = 772,0 MBq, three significant figures from 300 MBq and 110 min (the clock times are exact); the mistakes 116,6 / 600 / 304,8 recomputed. Gamma naming now includes annihilation, consistent with the 511 keV photons elsewhere.
- Worked example: n_A = 2,353, n_B = 4,198, 2^1,845 = 3,59 → 3,6; solved symbolically first; the reasonableness check is a real second route.
- Interpret table recomputed from the XCOM μ/ρ values: d½ 1,85/0,271, 3,37/1,15, 4,06/1,95 cm; 20 cm of tissue lets through 0,055 %, 1,6 % and 3,3 %; ratios about 7 and 2; exactly one correct option.
- Annihilation: m_e c² = 8,187·10⁻¹⁴ J = 511 keV; tarkistus-2 f = 1,2355·10²⁰ Hz, mistakes 1,24·10¹⁷ and 7,71·10³⁸ right.
- Time of flight: the 0,40 ns pysähdy gives x = 6,0 cm on the side of the detector that saw its photon first; 0,3 ns gives 4,5 cm ("muutama cm").
- Other numbers: TT 80×, Tc-99m 6,3 % left after 24 h, 25 kGy ≈ 6 K, Am-241 1,6 % in 10 a, C-14 0,23 %, lead 3,9/0,26 mm → 15×, FDG 5,7 mSv, radiotherapy 5·0,40 = 2,0 Gy.
- The kontrasti graph is to scale (half-value points at 3,4, 1,1 and 2,2 cm; the 8 cm ends at 0,196 and 0,0065).
- The sim's generator, back-projection and readouts match lesson-answers.py (seed 73: 18,4 / 4,0 / 1,4 / 0 cm; 10 / 5 / 26 / 25,5 %). My own run over 100 seeds supports "jo 20:llä tai vasta noin 100:lla". simState has virhe and osuus at koe-1's locked kohde 1, ilmaisu 1.
- The model's limits are stated (2D ring, no attenuation, no positron range, no time of flight). The tumour's tracer concentration is 44–56× the body's ("monikymmenkertainen" holds).
- Predictions 1–3, kertaus, virhe and tarkistus-1: each has exactly one correct option, and every distractor's feedback is right.
- tarkistus-3 model answer and exit ticket agree with the theory (patient as a source, time, distance, shielding, the 511 vs 140 keV half-value thickness in lead).
