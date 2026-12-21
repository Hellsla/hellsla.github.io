VERDICT: PASS
CONTENT-HASH: 3251c555f3a25d47

## Blocking

## Polish
- inquiry.json ennuste-1, correct option — "yksi havainto ei kerro, missä kohdassa janaa" is true only when the arrival-time difference is not measured. The feedback states this condition but the option does not, and the theory says time-of-flight PET narrows the source to a few cm — add "kun saapumisaikojen eroa ei mitata" to the option.
- lesson.md:335 / inquiry.json tarkistus-2 — "noin $150\,000$-kertainen" uses 3,3 eV, while tarkistus-2 uses 2 eV (2,6·10^5). Both are right, but they read as two different numbers — name the reference ("violetin valon fotoniin") or use the same one in both.
- lesson.md:124 — "noin 59 keV:n kohdalla" is only Kα. Kβ is at about 67 keV, which is also below 80 keV — "voimakkaimmat noin 59 keV:n kohdalla".
- inquiry.json ennuste-2 feedback / johtopaatos model — "noin kolmasosa janoista" at large N: the model gives 32 % at N = 200 and 28,4 % at N = 1000 — "vajaa kolmasosa" or "noin 30 %" is closer.
- sim-spec.md and the lesson-answers.py comment (lines 971–976) — after the tie-break change, base seeds 1–100 (seed +1000) give median distances of 3,2 cm at N = 10 and 1,4 cm at N = 20, not 3,8 and 1,8 cm. The N = 10 point is (6, −1), not (6, 1). Nothing a student reads depends on these figures — update the comments.

## Checked
- One script recomputed every number with my own formulas: XCOM HVLs (3,37/1,15 cm at 60 keV; 1,85/0,27 and 4,06/1,95), 20 cm transmissions 0,055/1,6/3,3 %, ratios 6,7/2,2, worked example n = 2,353/4,198 → 2^1,845 = 3,59 → 3,6, E = m_e c² = 8,187·10⁻¹⁴ J = 511 keV, f = 1,24·10²⁰ Hz and mistakes 1,24·10¹⁷/7,71·10³⁸, transfer 772 MBq and mistakes 116,6/600/304,8, virhe 0,361·0,151 = 0,054, CT 80×, ToF 0,40 ns → 6,0 cm and 0,3 ns → 4,5 cm, Tc 6,3 %, Am −1,6 %, 25 kGy → 6,0 K, Pb 15×, 5·0,40 = 2,0 Gy, PET dose 5,7 mSv, bone scan 2,9 mSv.
- Simulation in Playwright: simState for every case and both modes. The one-tumour values at N = 10/20/50/200/1000 are 4,1/1,0/1,0/0/0 cm and 30/20/30/32/28,4 %, the same as lesson-answers.py and the numbers in ennuste-2, the johtopaatos model and sim-spec. Singles mode gives virhe −1 and no image.
- The new tie-break (the equal-maximum pixel nearest the centroid) is the same in sim.js and lesson-answers.py. A port of my own over 100 seeds supports "jo 20:llä tai vasta noin 100:lla".
- The model box's "monikymmenkertainen pitoisuus": about 44×. The limits are stated: no attenuation, scatter, randoms, positron range or ToF, 2D ring.
- koe-1 locks kohde and ilmaisu, varies N from 0, and simState has the keys virhe and osuus.
- Exactly one correct option in each choice item, and every distractor's feedback is physically right.
- Kontrasti graph to scale: the half points at 3,4 and 1,1 cm, the quarter point at 2,2 cm, curve ends 0,196 and 0,0065.
- The layer model's mean-energy condition and annihilation "lähes levossa" are stated.
- Säteilylaki principles, worker limit 20 mSv/a, no dose limit for patients; 60 Gy in 2 Gy fractions.
- The exit ticket, summary and theory agree.
