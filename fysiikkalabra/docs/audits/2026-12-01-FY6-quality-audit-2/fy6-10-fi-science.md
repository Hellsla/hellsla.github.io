VERDICT: PASS
CONTENT-HASH: ae1c92122e8dcf22

## Blocking

## Polish
- content/fi/FY6/fy6-10/lesson.md:49 — Minor (borderline B): "Jos johde kuitenkin yhdistetään hetkeksi maahan … johde jää varatuksi" leaves out two things. The conductor stays charged only if the earth connection is broken while the charged body is still near, and the charge it keeps has the opposite sign to the charged body. Fix: "… ja maayhteys katkaistaan ennen kuin varattu kappale viedään pois, johde jää varatuksi vastakkaismerkkisesti."
- content/fi/FY6/fy6-10/inquiry.json:115 — Minor (consistency): ennuste-3 `pending` says "kun Teoriatiivistelmä on näkyvissä", but the stage is now called *Teoria*. Fix: "kun Teoria on näkyvissä".
- lessons/FY6/fy6-10/lesson-answers.py:30 — Minor: `vety-suhde` (2,3 · 10^39) computes a number that neither lesson.md nor inquiry.json uses (it belongs to exercise L3-02, which answers.py already covers). Fix: drop the line, or add the comparison to the text.

## Checked
- Recomputed in one script with my own k = 8,98755e9 and e = 1,602177e-19, against lesson-answers.py: −50 nC → 3,1e11 electrons; 1 C = 6,24e18 e; graph points 4,0 / 1,0 / 0,44 / 0,25 mN; worked example 0,240 mN, 0,96 mN at half the distance, about 24 mg; koe-1 3,99 / 0,999 / 0,250 mN and ratio 16; koe-2 2,00 mN; Etsi virhe 5,6e-4 vs 5,6e-8 and 1,1e-7 N; siirto 0,923 mN with mistakes 0,0461 and 9,23e-5; tarkistus-2 30,0 nC with mistakes 900 and 3000; exit ticket 2 and 1; pysähdy 0,10 N; spark current about 1 A. Every number agrees.
- The sim's readout formatting gives the numbers the feedback quotes (3,99; 0,999; 0,250; 2,00 mN).
- sim.js implements F = k|q1q2|/r² in mN, equal and opposite F21 and F12, the right direction for each sign case, no force when q = 0 (stated in `model`), and field lines traced from the superposed field with heads along E. simState carries F, F21 and F12, the keys koe-1 and koe-2 measure.
- koe-1 locks q1 and q2 and varies r; koe-2 locks q1 and r and varies q2. Each isolates its variable.
- Each prediction has exactly one correct option, and every distractor's feedback names the right physics. Ennuste-3 (polarisation) agrees with the theory.
- The kuvaaja polyline is to scale: I checked the pixels at 2,9, 3 and 12 cm. The check-graph point (3,0 cm; 8,99 mN) sits on the 9 mN gridline.
- The coulomb, influenssi and kentta figures show the right directions and induced charges, and the hankaus charge counts sum to zero.
- The Coulomb law's conditions are stated: point charges, centre distance for spherical symmetry, close conducting spheres, vacuum k. All content is within FY6 scope (field qualitative only).
- Theory, summary, misconception box, johtopäätös and exit ticket agree with each other.

## Scores
- Dimension 1 (physics accuracy): 5 — all numbers recomputed and correct, models and conditions stated, the mechanisms (electron transfer, induction, polarisation) are right.
- Dimension 6, physics consistency: 5 — the text, the sim, the inquiry feedback and the exit ticket say the same; one outdated stage name only.
- Findings: 0 Critical, 0 Major, 3 Minor (the earthing condition is borderline B, the other two are consistency polish).
