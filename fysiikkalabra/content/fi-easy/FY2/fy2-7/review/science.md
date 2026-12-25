VERDICT: PASS
CONTENT-HASH: 60b3dee857e1a841

## Blocking
None.

## Polish
- inquiry.json:215 — the second sentence states a fact instead of something the student ticks as done — "Mainitsin myös, että häviöt 4 % ja 9 % ovat tilastotietoa." (wording).
- inquiry.json:312 — equal length and water temperature are only implied — add "Putket ovat muuten samanlaiset." (C, repeated).

## Checked
- Previous Blocking item fixed: the prompt (inquiry.json:209) now asks which numbers are model values and which are statistics; the criterion (:215) covers both kinds.
- The prompt, model answer and criterion agree with the data blocks: the 10 MW table is `source: model`, the network losses are `source: statistics` with a named source and year.
- Recomputed: loss proportional to 1/U² from 0.80 MW at 20 kV gives 0.026 MW (110 kV) and 0.0020 MW (400 kV), so 8.0 % and 0.020 % of 10 MW.
- Recomputed: 3 of 83 TWh is 3.6 %, about 4 %; 3.3 of 36.0 TWh is 9.2 %, about 9 %.
- Every criterion asks only what the prompt and the data give.
- Delta judged only: the rest of the lesson was not judged again, and the statistics were not compared with the source.
- Hash the same at the start and at the end.
