VERDICT: PASS
CONTENT-HASH: 1d79c35a8d56bc2e

## Blocking

## Polish

## Checked
- Delta only, with the git diff of exercises.json and solutions.md since the last passed report; the other tasks rest on that report.
- L2-01 recomputed from the task text: a = 8.0/4.0 = 2.0 m/s², μ = (g sin 20° − a)/(g cos 20°) = 0.1470; answers.py, the answer 0.14701 and the solution (0.147, shown 0.15) agree.
- Intermediate values 3.355 and 9.218, g sin 20° = 3.4 m/s² and tan 20° = 0.36 are right; the assumptions (constant acceleration, no air drag, start from rest) are in the task.
- The page's own check function, run in Node with the built page's step 0.01: 0.15 and 0.147 accepted, 0.14 "close", 0.138 (the N = mg error) rejected.
- L2-01 diagram: G 196.2, N 184.4, F_μ 27.10 give a net 2.0 m/s² down the slope for 20 kg; directions right, a drawn apart from the forces.
- The diagram was seen in a separate headless render of the built page's SVG with plain letters instead of KaTeX; the whole page was not opened.
- Hash the same at the start and the end.
