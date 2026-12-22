VERDICT: PASS
CONTENT-HASH: 1ceb674034e12af7

## Blocking

## Polish
- solutions.md:145 (L2-05, Annettu) — lists "kärry kiihtyy tasaisesti" as given, but the task does not say it (L2-06's Periaate assumes the same). The data support it. — Say that the points lie close to a line, so the acceleration is constant, or add it to the task.
- exercises.json:74 (L1-06, option "Ylöspäin") — "painon vastavoima" is a wrong name: the reaction to the weight acts on the Earth, and the upward force on the car is the road's support force. The feedback does not correct it. — Name the support force in the feedback, or drop the term from the option.
- exercises.json:318 (L2-07, option "portit mittaavat nopeuden suoraan") — the feedback corrects only the claim about constant acceleration. — Add that the gates measure a time, from which a mean velocity is calculated.

## Checked
- Previous blocking item: L1-08 now says "Ilmanvastus on pieni" in the task, so exactly one option is right and the feedback and solution agree with it.
- Previous polish: L3-04 (two figures, unrounded speeds named), L3-05 (3,6 m), L1-09 (1,614 s²) and L1-10 (factor 8,8 over 3) are right.
- All 18 numeric answers recomputed with own formulas and own least-squares fits: they agree with exercises.json and answers.py. The rounded answers are inside the tolerances.
- Fits: L2-05 0,837t + 0,217; L2-06 slope 0,577, a = 1,154 (1,151 through the origin); L3-05 −0,811t + 2,420, turning at 2,99 s, s = 3,61 m.
- L3-04: accelerations 5,0; 3,6; 2,9; 2,4 m/s²; distances add up to 128,3 m; the chords lie under the curve, so the area is slightly too small.
- L1-06, L1-08, L1-10, L2-07, L2-08: exactly one correct option each; the numbers in the feedback recomputed.
- L1-09: 24,79 m/s² matches docs/mafy-arvot.tsv (the MAFY site was not opened).
- Six task figures seen rendered from the existing preview page: ex-tv and ex-tangent are to scale and readable at the points used; the four option arrows match their texts.
- Scope: kinematics only, apart from one g sin α remark in L3-05's reasonableness check.
- Hash the same at start and end.
