VERDICT: PASS
CONTENT-HASH: d34f78e9e7263a2d

## Blocking

## Polish
- exercises.json:174 (L2-01) — "lähtee levossa liukumaan" — "lähtee levosta liukumaan"; the same in the solution's Annettu.

## Checked
- Mode: delta review. Only L2-01 changed (task, solution, answers.py), confirmed from the git diff since the previous report; the other tasks rest on the earlier reviews.
- Recomputed from the task text: a = 8.0/4.0 = 2.0 m/s²; μ = (g sin 20° − a)/(g cos 20°) = 0.1470. Agrees with the key and answers.py.
- Diagram data for a 20 kg sled: G 196.2 N, N 184.4 N, F_μ 27.10 N; the net force along the slope gives 2.0 m/s². Friction up the slope, a down: right.
- Tolerance: the shown answer 0.15 is 2.03 % from the key, but the page also accepts half a unit of the last shown digit (data-step 0.01 in the preview), so 0.15 is accepted. The typical error N = mg gives 0.138 and is not accepted.
- Reasonableness: g sin 20° = 3.4 m/s², tan 20° = 0.36, and 0.15 lies in the stated range 0.05–0.3.
- Two significant figures, limited by 8.0 m/s and 4.0 s. Conditions stated: constant acceleration, no air resistance.
- Hash the same at the start and the end.
