VERDICT: PASS
CONTENT-HASH: cda1ade395d6557f

## Blocking
None.

## Polish
- solutions.md:446 L2-08 Järkevyys — carried: "noin 1400:aa voimalaa … tuhansien voimaloiden suuruusluokkaa": 1400 is about a thousand — "noin tuhannen voimalan suuruusluokkaa" (C).

## Checked
- Delta judged: the git diff of exercises.json, solutions.md and answers.py since 9418787.
- L2-07 recomputed: (820 - 45) g/kWh · 2.2·10⁹ kWh = 1.705·10¹² g = 1.705 million t → 1.7 (two figures from 2.2 TWh). Coal alone 1.804, ratio 0.945; 820 : 45 = 18.2. Task, table, solution and answers.py use the same values; no wind value is left in a). Part b) (nuclear: 12 g/kWh, 60 a) still follows from the table.
- Answer check for L2-07: 1.7 is accepted; the wind source (1.78) gets "close" and is not accepted; forgetting the subtraction (1.80) is rejected.
- Other wording in the delta: uranium is limited and does not form again on a human time scale (right); L2-10 accepts about ±4 %, equal to its tolerance 0.04.
- Every numeric answer of the set lies within its tolerance of the answers.py output; answer and tolerance of the shared tasks are the same in fi, en and fi-easy. The unchanged tasks were not read again.
- Answer checks computed from the rule in templates/virhe.js; the built page was not opened in a browser.
