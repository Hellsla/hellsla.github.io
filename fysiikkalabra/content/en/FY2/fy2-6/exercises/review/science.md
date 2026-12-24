VERDICT: PASS
CONTENT-HASH: 51ffe33ab8fee4c3

## Blocking
None.

## Polish
- solutions.md:446 L2-08 Reasonableness — "about 1400 turbines …, a number of the order of thousands": 1400 is about a thousand — "of the order of a thousand" (C, outside this diff).

## Checked
- Delta judged: the git diff of exercises.json, solutions.md and answers.py since 9418787.
- L2-07 recomputed: (820 - 45) g/kWh · 2.2·10⁹ kWh = 1.705·10¹² g = 1.705 million t → 1.7 (two figures from 2.2 TWh). Coal alone 1.804, ratio 0.945; 820 : 45 = 18.2. Task, table, solution and answers.py use the same values; no wind value is left in a). Part b) (nuclear: 12 g/kWh, 60 a) still follows from the table.
- Answer check for L2-07: 1.7 is accepted; the wind source (1.78) gets "close" and is not accepted; forgetting the subtraction (1.80) is rejected.
- Other wording in the delta, compared with the Finnish: the regulating-power feedback, the question in the wind-share task ("For which production method did the energy decrease the most") and the Find line of L2-06. Same physics, no number changed.
- Every numeric answer of the set lies within its tolerance of the answers.py output; answer and tolerance of the shared tasks are the same in fi, en and fi-easy. The unchanged tasks were not read again.
- Answer checks computed from the rule in templates/virhe.js; the built page was not opened in a browser.
