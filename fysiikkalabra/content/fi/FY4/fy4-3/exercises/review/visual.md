VERDICT: FAIL
CONTENT-HASH: 52da159818043105

## Blocking
- [Major] exercises.json, fy4-3-L1-01 and fy4-3-L1-03 (`reason_prompt`, `reasons`) — the new "Mikä laki perustelee vastauksen?" step, its options and feedback never appear on the page. Both tasks are numeric, and `scripts/build.py` calls `exercise_choice`, the only place that renders `reasons`, only for `choices`, `statements` or `order` (line 937). The built preview/fy4-3.html contains none of the texts, and no capture shows them, also after answering 18 correctly. — The student never gets the justification step, so the authored content is missing. — Render `reasons` for numeric exercises too (a shared build change, with a lint and layout check), or move the two-stage step to a form that renders. Then capture and review the step at 390 px.

## Polish

## Checked
- open-exercises-1280-1 and stage-exercises-390-1 (fy4-3).
- Own 390 px captures of 4-1 and 4-2 with answers entered and solutions open: 4-1 "Oikein", no reason step.
- preview/fy4-3.html searched for the reason texts (absent); build.py lines 879–937.
- The diff holds no other changes.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
