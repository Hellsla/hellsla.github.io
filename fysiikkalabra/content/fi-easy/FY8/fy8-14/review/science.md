VERDICT: FAIL
CONTENT-HASH: 1f423e4edd6a13ac

## Blocking
- inquiry.json:578 (simulaatio `calc`) with sim.js:1124–1129, inquiry.json:532, 635 — **A**. The calc box says "Kirkkain kohta on se piste, jossa osumia on eniten". The new tie rule instead reports the centroid of all equally bright pixels, and that centroid can be a dim pixel. At koe-1's own N = 20 (one tumour), the pixels (5, 4) and (6, −1) tie at 5 hits. The readout gives (5,5; 1,5) cm, shown as "(6, 2)", where the image has only 2 hits. So the "kirkkain kohta" and the "1,6 cm" in ennuste-2's feedback and in the model answer are not the bright spot the student sees: the real bright spots are 1,0 cm and 4,1 cm from the tumour. With two tumours it gets worse. At N = 20 the centroid has 0 hits, and at N = 50 it is (−0,5; −0,5), midway between the tumours. Fix: report an actual pixel. One way is to take the tied pixel nearest the centroid, then update the N = 20 value in sim-spec, lesson-answers.py, ennuste-2 and johtopaatos. The other way is to keep the centroid, but then say in `calc` that equally bright pixels give their centre point, which can lie between two bright spots, and label the readout to match.

## Polish
- lesson.md:355: "noin 150 000-kertainen näkyvän valon fotoniin" holds only for violet light (3,3 eV). Tarkistus 2 uses 2 eV, which gives 2,6·10^5. Write "violetin valon".
- inquiry.json:532: "Suurillakin N:n arvoilla … noin kolmasosa (kun N oli 10 ja 20, 30 % ja 20 %)". The bracket gives small N values for a claim about large N. Give the values at N = 200 and 1000 instead (32 % and 28 %).
- sim.js:1141: with no tumour, the tie centroid can fall in a dark area (N = 10: (−4,4; −12,8) cm, 1 hit against a maximum of 3). The fix in Blocking covers this too.
- lesson-answers.py:997: the comment says "10: (6, 1)", but the computed value is (6, −1). Only the comment is wrong.

## Checked
- I recomputed everything in one script: the worked example (n_A 2,353, n_B 4,198, 3,59 → 3,6), siirto 772 MBq with its mistakes 116,6, 600 and 304,8, tarkistus 2 1,235·10^20 Hz with its mistakes 1,24·10^17 and 7,71·10^38, E_γ 511,06 keV, the pysähdy values 80× and 6,0 cm and 1/8, Etsi virhe 0,054, Tc 6,3 %, Am 1,6 %, ΔT 6,0 K, C-14 0,23 % and TOF 4,5 cm.
- Interpret table from NIST μ/ρ: 1,85/0,271, 3,37/1,15 and 4,06/1,95 cm, ratios about 7 and about 2, transmissions 0,05/1,6/3,3 %. Exactly one correct option.
- Sim in Playwright against lesson-answers.py, all three cases at N = 10, 20, 50, 200 and 1000: identical xmax, ymax, virhe and osuus (case 1: 4,12/1,58/1,0/0/0 cm and 30/20/30/32/28,4 %).
- koe-1: kohde and ilmaisu are locked, the slider step of 10 reaches every N asked for, and simState has virhe and osuus.
- The model box's limits are stated (no time of flight, attenuation, scatter, randoms or positron range; 2D ring).
- Kontrasti graph (to scale), sädehoito 5 × 0,40 = 2,0 Gy, lead half-value thickness 3,9 mm against 0,26 mm, ratio 15.
- Every distractor's feedback, both explain model answers and the exit ticket agree with the theory. The dose principles (worker 20 mSv per year, no dose limit for patients) are right.
- Scope is within the FY8 content "soveltaminen lääketieteessä ja teknologiassa".
