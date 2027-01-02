VERDICT: PASS
CONTENT-HASH: 3f24d68a6b268956

## Blocking
None.

## Polish
- exercises.json:219, 388, 458 (L2-03, L2-10, L3-03) — the solutions use tan θ = x : L for a screen perpendicular to the beam, but these three tasks do not say it (the other screen tasks do) — add "kohtisuorassa sädettä vastaan".
- solutions.md:122 (L3-01) — "tulos pätee jokaiselle hilalle" holds for gratings where the second-order red exists (d > 1400 nm) — "jokaiselle hilalle, jolla toisen kertaluvun punainen maksimi syntyy".
- solutions.md:258 (L3-05 c) — the substitution shown, (0,7374 − 0,74) : 0,74, gives −0,35 %; −0,36 % comes from the unrounded mean — show 0,73737 or round to −0,4 %.
- solutions.md, L3-05 — θ₂ is the angle of the second measurement in a) and of the second order in b) — name the latter θ_{k=2}.

## Checked
- All 21 numeric answers recomputed from the task texts with own formulas: they agree with exercises.json and answers.py.
- L2-11, changed model answer: the phase difference grows from slit to slit. With 300 slits, at the first zero slit j and slit j + 150 differ by exactly half a period, so the pairs cancel. The cause is right and agrees with the correct option and its feedback; "lähes kokonaan" allows for the weak secondary maxima.
- Multiple choice (L1-06, L1-10, L1-11, L2-07, L2-08, L2-11): one correct option each, same as `answer`; distractor feedback right.
- Every `mistakes` value reproduced from the error its feedback names.
- Highest orders: L1-08 d/λ = 4.24, L2-01 3.70, L3-02 2.46, L3-05 1.39 (second order needs sin θ = 1.44).
- L2-05: the eight sines and the slope 0.06337 through the origin reproduced; the line through the origin is justified by the grating equation.
- L3-04: the table follows cos²(πx / 5.0 mm) within 0.01; maxima 5.0 and 10.0 mm, minima 2.5 and 7.5 mm.
- Figures from their code: setup-q k = 2 at 70.0 cm and k = 1 at 31.2 cm; spectrum-q edges at 10.1 and 17.8 cm. To scale, and the answer is not given.
- L2-08: 13.0 cm to 19.9 cm, factor 1.53.
- Scope: nothing beyond the lesson and FY7; laser safety stated in the CD and DVD tasks.
