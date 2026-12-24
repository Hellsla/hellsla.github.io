VERDICT: PASS
CONTENT-HASH: 5079c5168c345c4d

## Blocking
None.

## Polish
- exercises.json:555 fy2-8-L3-04, last sentence — "Kirjoita vastauskenttään …" is not recognised by scripts/subpart.py, so the page gives no part-by-part feedback. — "Vastauslaatikkoon tulee kohdan b) ennustettu kasvu vuodesta $2020$ vuoteen $2040$."

## Checked
- Delta judged: the git diff of exercises.json, solutions.md and answers.py since 2b762fb.
- L2-02 recomputed: (820 - 41) g/kWh · 3600 kWh = 2 804 400 g = 2.8044 t → 2.8 t; coal 2.952 t, rooftop panels 0.1476 t (5 %). 41 g/kWh is the lower limit of the lesson's 41–48. Check: 2.8 accepted; the wind source (2.9) "close", not accepted; coal alone (2.95) rejected.
- L3-04 recomputed: slopes 1.1, 1.55 and 2.2 ppm/a; increase 2.2 · 20 = 44 ppm, 414 + 44 = 458 ppm; whole data 97/60 · 20 = 32 ppm → 446 ppm. The box asks for the increase; 44 accepted, 32 and 458 rejected.
- Other wording in the delta (the atmosphere's feedback, the emissions table by sector, CO₂ equivalent as a joint effect, the fuel factor without the whole life cycle, the uncertainty sentence): right and no number changed.
- The scope also names a teacher-approved figure change; I did not judge the figure from an image.
- Every numeric answer of the set lies within its tolerance of the answers.py output; answer and tolerance of the shared tasks are the same in fi, en and fi-easy. The unchanged tasks were not read again.
- Answer checks computed from the rule in templates/virhe.js; the built page was not opened in a browser.
