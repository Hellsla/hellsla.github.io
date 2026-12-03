VERDICT: FAIL
CONTENT-HASH: d4daf68bdbf21366
EXERCISES-HASH: 6bc95d2c0a5c1777

Quality audit, science, fi fy8-13 (lesson and exercise set), round 1. The hashes were the same at the start and at the end. Every number was recomputed in one script with my own formulas, compared against exercises.json, answers.py and lesson-answers.py.

## Blocking
- **Major, A, fix class C.** `exercises/exercises.json:106` and `exercises/solutions.md:126` (L2-02). The task asks how long the worker may work before the dose reaches 100 µSv. That is an "at most" value: t = 4,1667 h. The answer is rounded up to 4,2 h, which gives 4,2 h × 24 µSv/h = 100,8 µSv and goes over the limit. The house rule (P7) says to round a limit to the safe side, which gives 4,1 h. With the 2 % tolerance, a student who writes 4,1 h is marked wrong, because the accepted band is 4,116–4,284. Fix: change the answer to 4,1 h, give the reason as the safe-side rounding, and widen the tolerance so that 4,1–4,17 is accepted (for example 0.03).
- **Major, A, fix class C.** `exercises/exercises.json:338` and `solutions.md:426` (L3-05). This has the same flaw. t = 25 µSv : 10,61 µSv/h = 2,357 h, rounded up to 2,4 h, which gives 25,5 µSv. Under the house rule the answer is 2,3 h, and the 4 % tolerance band (2,304–2,496) rejects it. Fix: change the answer to 2,3 h, state the reason, and set a tolerance that accepts 2,30–2,36.
- **Minor, A.** `exercises/exercises.json:301` and `solutions.md:381` (L3-04 d). The answer is "enintään olla": 58,75 Bq/m³ is rounded up to 59. It should be 58. A student who writes 58 is still accepted. Fix: change the stated answer and the rounding reason.

## Polish
- **Minor, B.** `exercises/exercises.json:66` and `solutions.md:244` (L1-06) say "sievert kuvaa (säteilyn) terveysriskiä". The lesson and the glossary limit this to the long-term cancer risk of small doses for an average person. Fix: add "keskimääräistä pitkän aikavälin".
- **Minor, B.** `lesson.md:285`: "radonin mittaaminen ja korjaaminen on tehokkain tapa pienentää omaa säteilyannosta". This holds when the home's radon concentration is high. Fix: add "kun kodin radonpitoisuus on suuri".
- **Minor.** `inquiry.json:107`: the pending text names "Teoriatiivistelmän", but the stage is called Teoria. This is a consistency point, not physics.
- **Minor, C.** sim.js `beam()`: the photons are drawn as a flat 2D fan, so the window flashes fall off roughly as 1/r, not 1/r². The Mallin oletukset box already says the readings are calculated and the photons are only a picture, so I did not count this as a finding. Optional: say "kuva, ei lukumäärä" next to the photons.

## Checked
- All 22 numeric answers match my own recomputation (deviation ≤ 1,9 %). L2-06: k_ka = 100,875, giving 11,2. L2-10: 15,16. L3-06: 4,0 h, and 25 cm in part c.
- Worked example: 4,0 mSv (D = 1,67 mGy, H_T = 33 mSv), solved symbolically first. Siirto: 12,5 µSv, and every mistake value is right (37,5; 25; 50; 750). Etsi virhe: 1,2 mSv.
- The sim's readings are 40/r² · 0,5^(x/6) and match lesson-answers.py. koe-1 and koe-2 lock t and the other distance parameter, and the `Hdot` key is present. Every number in the prediction feedback matches.
- Figures: the lahteet bars are to scale (63,5 px/mSv). The suoja curve passes through 40, 20, 10 and 5. vaimennus is 80·0,5^(d/5) on 0–25 cm.
- Sources: STUK-A263 gives 5,9 / 4 / 1,1 / 0,76. The other figures check out: 94 Bq/m³, 300 and 200 Bq/m³, dose limits of 20 and 1 mSv, ICRP 103 w_T (summing to 1) and w_R, and a Cs-137 half-value layer of about 5,4 mm in lead and 3,9 cm in concrete.
- Physics checks: 1 Gy heats water by 2,4·10⁻⁴ K. Radon decays in one breath about 10⁻⁵ of the time. The stack-effect mechanism and the alpha-emitting decay products are right.

## Scores
- Dimension 1 (scientific correctness): **4**. The physics, sources and models are correct and their conditions are stated. Two limit times are rounded to the unsafe side.
- Dimension 6 (physics consistency): **4**. Theory, sim, inquiry, figures and exercises agree. The L1-06 "terveysriski" wording is broader than the lesson's own definition.
