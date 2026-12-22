VERDICT: FAIL
CONTENT-HASH: 0f72db3402787bb5

## Blocking
- [Major] exercises.json fy4-3-L1-01 and L1-03 (tasks 4-1, 4-3) — the new `reason_prompt` and `reasons` never appear on the page. These tasks are numeric, and scripts/build.py (about line 937) calls `exercise_choice` only when a task has `choices`, `statements` or `order`. The capture of 4-1 shows no reason question, and the built preview/fi-easy/fy4-3.html has no "Mikä laki perustelee" — the added content this delta is about is missing, so no student can answer it or read its feedback — render `reasons` for numeric tasks too (shared build change: `exercise_choice` must not require `choices`; check the page afterwards), or restructure the two tasks. The Finnish set has the same fields.

## Polish
(none)

## Checked
- content/fi-easy/FY4/fy4-3/review/shots/fy4-3-open-exercises-1280-1.png (4-1: task and solution intact, no reason block) and fy4-3-stage-exercises-390-1.png.
- build.py rendering path and built preview HTML, to confirm the absence.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
