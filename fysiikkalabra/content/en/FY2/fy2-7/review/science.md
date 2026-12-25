VERDICT: FAIL
CONTENT-HASH: e3f9d2a979763549

## Blocking
- inquiry.json:209 (with criterion :215) — B: "Also say whether the numbers are model values or measured results" treats all the numbers as one kind, but the task uses two: the 10 MW table is `source: model` (8.0 % and 0.020 %), while about 4 % and 9 % are 2024 statistics (`source: statistics`, estimates calculated from rounded figures). Neither alternative is right for all of them, and "measured results" does not describe the statistics exactly. The criterion checks only the 10 MW values, so a student who calls every number a model value can tick it with real national data misclassified — prompt: "Also say which numbers are model values and which are statistics."; criterion: "I mentioned that the 10 MW values in the table were examples from a model and that the loss shares 4 % and 9 % are statistics." The model answer already separates the two and can stay.

## Polish
- lesson.md:74 — the check question does not say that the lines are alike — "Two power lines with identical wires …" (C, repeated).
- inquiry.json:164 — holds when the loss is about the same, as in the table — "When the loss is about the same, …" (C, repeated).
- inquiry.json:312 — equal length and water temperature are only implied — "Two otherwise identical district heating pipes …" (C, repeated).

## Checked
- Delta judged: one sentence added to the prompt of the conclusion (inquiry.json:209), against its data activities, model answer and criteria. The rest of the lesson was not judged again.
- Recomputed: loss proportional to 1/U² from 0.80 MW gives 0.026 and 0.0020 MW, so 8.0 % and 0.020 % of 10 MW; grid 3 of 83 TWh is about 4 %; district heating 3.3 of 36.0 TWh is 9.2 %.
- The other three questions of the prompt still match the model answer and criteria 1–3.
- The statistics were not compared with the source.
- Hash the same at the start and at the end.
