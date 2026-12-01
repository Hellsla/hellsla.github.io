VERDICT: FAIL
CONTENT-HASH: 09416bd473bec29b

Exercise-set hash: 4334b85dabe8a52a. Both hashes were the same at the start and at the end.

## Blocking
- content/en/FY8/fy8-12/lesson.md:297 (Common misconception) — **B, Minor.** "the gamma, X-ray and electron radiation used in conventional sterilisation … and in medicine … its energy is not enough to change nuclei". This holds for diagnostic X-rays and Co-60 (1.17 and 1.33 MeV), but not for all medical radiation. Radiotherapy linacs run at 15–18 MV, which is above the (γ,n) thresholds (Pb-208 7.4 MeV), and they do activate their heads. Exercise L3-06 itself uses a "20 MeV photon of a radiotherapy machine". The Finnish text (fi lesson.md:299) says the same. — Fix: "…used in conventional sterilisation and in X-ray imaging (photon energies of a few MeV at most)…", or add "below about 10 MeV". Make the same change in fi.

## Polish
- inquiry.json:64 (ennuste-1, correct option) — Minor. The feedback calls the alpha source's $9$ counts behind aluminium "the level of background … within random variation". The model's background mean is 4, so P(N≥9) ≈ 2 %. I recomputed this from the seed in node and in Python: the value is the sim's real first count. — Fix: either say "background only (the mean is 4; a single count can reach 9)" or change the seed so the count lands nearer 4.
- inquiry.json:325 (siirto) — Minor, C/B. The task gives the "maximum photon energy" 60 keV with $d_{1/2} = 0.12$ mm (the monoenergetic 60 keV value, XCOM 0.122 mm). A real 60 kVp spectrum is softer and hardens with depth, so $5.6\,\%$ is an upper estimate. — Fix: "assume for simplicity that all photons have 60 keV".
- exercises/solutions.md:562–566 and 589–596 (L2-09, L3-07) — Minor. Finnish decimal commas in English: `2{,}5`, `0{,}17678`, `141{,}42`, `3{,}9120`, `67{,}73`. In L2-09 there is also no blank line between Substitution, Answer and Reasonableness. — Fix: use decimal points and add the blank lines.
- solutions.md (L2-01, L2-03, L2-04, L3-01) — Minor. The box answers (6.6, 5.34, 70.9, 482) do not match the precision of the rounded answers in the solutions (6.60, 5.3, 71, 4.8·10²). All are within tolerance. No fix needed.

## Checked
- One script recomputed all 21 numeric answers with my own formulas. All are within tolerance: L1-01 18.896, L2-02 0.81083, L2-03 5.338, L3-02 34.99, L3-04 11.99 (c 79.6), L3-05 2.997 kBq, L3-07 67.73 (rounded up, right for a minimum), L1-09 order A 17.7 > B 11.9 > E 8.66 > C 6.25 > D 3.26.
- The sim (live sim.js; its physics lines are the same as the packet's copy) was run in node and matches lesson-answers.py and every quoted model value: koe-1 5/5/550/577, koe-2 3/9/4/535, koe-3 590/332/175/89/57, net ratio 0.29 after 10 mm.
- The sim's beta model: μ = 6.6 cm²/g and the Katz–Penfold range for 2.28 MeV, 1.10 g/cm² (≈ 4 mm Al). The model box states its limits.
- The half-value thicknesses (Pb 5.5, Fe 12, Al 34, concrete 39, water 81 mm) agree with NIST XCOM. The interaction crossovers (water 0.03/25 MeV, Pb 0.5/5 MeV) and the L3-06 table are plausible.
- Figures: on the energy log axis, 12.6 eV, 1.7–3.3 eV, 60 and 662 keV are placed correctly. The attenuation graph is to scale (Pb at 5.5/11/16.5 mm, Al 0.60 at 25 mm). The tuntematon graph has 800 at d = 0 and $d_{1/2}$ = 12 mm.
- Worked example 23.77 → 24 mm, solved symbolically first. Siirto 5.568 %; the distractors 84.7, 94.4 and 12.0 are right.
- fi and en carry identical numbers in lesson.md, inquiry.json, exit-ticket.json, exercises.json and solutions.md (a multiset comparison after normalising the decimal sign).
- Every choice item has exactly one correct option, and each distractor's feedback is right.

## Scores
- 1 Physics correctness: 4. All numbers, the models and the sim are right. One missing condition (medical radiation energies).
- 6 Consistency (physics): 4. Theory, sim, inquiry and exercises agree. The misconception box conflicts mildly with L3-06's 20 MeV radiotherapy photon.
