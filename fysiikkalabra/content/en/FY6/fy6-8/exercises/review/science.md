VERDICT: PASS
CONTENT-HASH: 8cbb1f071bdd685d

## Blocking

## Polish
- lessons/FY6/fy6-8/answers.py, L2-06 — its data rows (0,40, 0,60 and 0,80 A) are not the task's table rows (0,30, 0,50 and 0,70 A); the task's own table gives 0,396 A, so the answer 0,4 A stands — copy the task's table.

## Checked
- Judged: the changes since the previous PASS, in the context of their tasks; the unchanged solutions were not read again line by line.
- New figure task-cells (L3-02), seen rendered: three cells in series, each with its internal resistance, the middle one reversed (long plate and + on its left), lamp 4,0 Ω in the same loop. It shows only given data; no net voltage or current. Its description says the same.
- L3-02 recomputed from the figure: (1,5 − 1,5 + 1,5) V : (4,0 + 3 · 0,25) Ω = 0,316 A. Hints: 0,947 A (none reversed) and 0,375 A (no internal resistance) are right.
- One script recomputed all 18 numeric answers from the task tables (the values read from the graphs taken from answers.py); exercises.json and answers.py agree.
- Also changed since this report's last PASS: the wrong-answer hints; values and feedback are right.
- figures.json was completed during the review: the new figure's translated description and the label "jokainen" were read and match the Finnish. The hash is of that version, read again at the end.
- Re-checked after the last edit: the task-cells description now says "a source voltage of 1.5 V", the task's own term; its values and cell directions are unchanged and right.
- Re-checked after the last edit: in the Finnish description of task-cells "on oikealle" became "osoittaa oikealle", and the key in figures.json matches it; the drawing is unchanged and the cell directions are right. The hash is of this version.
