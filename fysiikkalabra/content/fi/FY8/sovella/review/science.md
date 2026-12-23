VERDICT: PASS
CONTENT-HASH: 10585f6d8af25412

## Blocking
None.

## Polish
- solutions.md:320 and 348 (s3 c, carried) — Kysytty still lists "epävarmempi piste", and a common mistake concerns naming it, although the task no longer asks which point is more uncertain. Kysytty also leaves out the other cause of uncertainty and its effect, which the task now asks for.
- s3 b tick 4 detail (carried) — describes only the fitted line; the tick also accepts the ratio of two distant points.

## Checked
- Delta review: judged only the change since my last report (3568948ee3859f74), the question text of s3 c. The diff shows no other change in tasks.json, solutions.md, answers.py or figures.py; the rest was judged in the earlier reviews.
- The earlier blocking item is fixed. The task now asks for everything the three ticks require: the uncertainty of both net rates (tick 1), another cause and how it affects the count rate (tick 2), and improvements for far and near points with reasons (tick 3, "Perustele").
- The new text is the wording of row 885 in docs/hyvaksynnat.md on branch origin/claude/b873-884-kirjaus. That row is not on main yet.
- The model answer covers all of it: the distance error and its effect on the rate, longer counting with its reason, and a stand for the near points.
- s3 c recomputed: net rates 3026 and 72 1/min; √94/71.6 = 13.5 % (13.9 % with the background's 2.1 1/min), so "noin 14 %"; √3048/3026 = 1.8 %; 1 mm at 3.3 cm changes the rate by about 6 %; four times the counting time halves the relative variation.
- Points are unchanged (3 in s3 c); practice.py check: OK, 84 points. The hash was the same at the start and the end.
