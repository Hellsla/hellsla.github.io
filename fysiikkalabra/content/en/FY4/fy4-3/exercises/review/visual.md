VERDICT: FAIL
CONTENT-HASH: ca5bf1620c0712d0

## Blocking
- [Major] exercises.json fy4-3-L1-01 and L1-03 ("reason_prompt", "reasons"); capture fy4-3-open-exercises-1280-1…5 and preview/en/fy4-3.html — the new justification step is nowhere on the page: build.py renders "reasons" only inside exercise_choice, which runs only for tasks with choices, statements or order, so on these numeric tasks it is silently dropped — students never see the change, and it cannot be visually verified (visual verification incomplete) — render reasons for numeric tasks (shared build.py change with a test), or write the tasks in a supported form, then recapture with the step answered.

## Polish
(none)

## Checked
- open-exercises-1280-1…5 (composite): tasks 4-1, 4-3 and neighbours; force diagrams, solutions and layout intact, but no "Which law justifies the answer?".
- preview/en/fy4-3.html searched for the new prompt and feedback texts: absent.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
