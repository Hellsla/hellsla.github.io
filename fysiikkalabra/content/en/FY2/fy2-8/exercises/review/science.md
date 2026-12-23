VERDICT: PASS
CONTENT-HASH: ac4dcba80a7d903a

## Blocking
None.

## Polish
- exercises.json:555 fy2-8-L3-04, last sentence — "takes the predicted increase of part b)" is not recognised by scripts/subpart.py, so the page gives no part-by-part feedback. — "The answer box takes the result of part b) as the predicted increase from $2020$ to $2040$ in ppm."
- solutions.md:156 fy2-8-L1-06 Model answer — carried: "simple radiative balance model" and "effective radiating temperature", while the option's feedback has the plain wording (C).
- solutions.md fy2-8-L2-12 Reasonableness — carried: about 1700 kg, not "about a thousand kilograms" (C).

## Checked
- Delta judged: the git diff of exercises.json, solutions.md and answers.py since 19a3d9d.
- L2-02 recomputed: (820 - 41) g/kWh · 3600 kWh = 2 804 400 g = 2.8044 t → 2.8 t; coal 2.952 t, rooftop panels 0.1476 t (5 %). 41 g/kWh is the lower limit of the lesson's 41–48. Check: 2.8 accepted; the wind source (2.9) "close", not accepted; coal alone (2.95) rejected.
- L3-04 recomputed: slopes 1.1, 1.55 and 2.2 ppm/a; increase 2.2 · 20 = 44 ppm, 414 + 44 = 458 ppm; whole data 97/60 · 20 = 32 ppm → 446 ppm. The box asks for the increase; 44 accepted, 32 and 458 rejected.
- L2-12, the four shortened reasons: exactly one is right, m = E_useful/(ηH) = 72 000 : (0.90 · 47) = 1702 kg; the others give MJ²/kg, 1379 kg and tens of kilograms, and their feedback fits.
- Bus and car task and the steady-decrease sentence: compared with the Finnish, same meaning; no number changed.
- Every numeric answer of the set lies within its tolerance of the answers.py output; answer and tolerance of the shared tasks are the same in fi, en and fi-easy. The unchanged tasks were not read again.
- Answer checks computed from the rule in templates/virhe.js; the built page was not opened in a browser.
