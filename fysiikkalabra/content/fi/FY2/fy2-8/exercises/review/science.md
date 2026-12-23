VERDICT: PASS
CONTENT-HASH: a395dab8c9761f03

## Blocking
None.

## Polish
- exercises.json:555 fy2-8-L3-04, last sentence — "Vastauskenttään tulee kohdan b) …" is not recognised by scripts/subpart.py, so the page gives no part-by-part feedback. — "Vastauslaatikkoon tulee kohdan b) ennustettu kasvu …"

## Checked
- Re-read now (B 936): the greenhouse multiple-choice task with its four options (exercises.json:53–78). The feedback now says that the escape of thermal radiation slows down: right; one correct option.
- Word search (radiation, slowing, mining, drilling, burning, life cycle) over exercises.json and solutions.md in fi, en and fi-easy; the sentences found were read, and none has the old errors.
- The lines below are carried over from the previous report, not redone.
- Delta judged: the git diff of exercises.json, solutions.md and answers.py since 2494c17.
- L2-02 recomputed: (820 - 41) g/kWh · 3600 kWh = 2 804 400 g = 2.8044 t → 2.8 t; coal 2.952 t, rooftop panels 0.1476 t (5 %). 41 g/kWh is the lower limit of the lesson's 41–48. Check: 2.8 accepted; the wind source (2.9) "close", not accepted; coal alone (2.95) rejected.
- L3-04 recomputed: slopes 1.1, 1.55 and 2.2 ppm/a; increase 2.2 · 20 = 44 ppm, 414 + 44 = 458 ppm; whole data 97/60 · 20 = 32 ppm → 446 ppm. The box asks for the increase; 44 accepted, 32 and 458 rejected.
- L3-06 answer: the reworded uncertainty sentence keeps its meaning; Denmark -513.48 : 627.89 = -81.8 %.
- Every numeric answer of the set lies within its tolerance of the answers.py output; answer and tolerance of the shared tasks are the same in fi, en and fi-easy. The unchanged tasks were not read again.
- Answer checks computed from the rule in templates/virhe.js; the built page was not opened in a browser.
