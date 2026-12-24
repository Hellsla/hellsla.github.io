VERDICT: PASS
CONTENT-HASH: 55b7c15a652a370d

## Blocking

## Polish
- (carried over) L3-04: the margin 33 m is computed from the unrounded 267 m, while the answer says 270 m; one word could say so (optional).
- fy4-12/ohitus: the car body is in the blue that figures.py reserves for velocity arrows, and the 147 m displacement arrow is the same blue. The labels make the meaning clear, so this is optional.

## Checked
- Mode: small delta review against the version passed before (ab69c82a12f3f6af), from the git diff since the commit that wrote that report. The rest of the exercise set was not re-read or re-judged; its earlier PASS stands. exercises.json is unchanged in that diff.
- Read: the diff of solutions.md and figures.py, and tasks L2-07 and L3-04 in full (task text and solution).
- L2-07, changed sentence "Taulukon ajan A on edellä": recomputed the lead 12t − t² as 20, 32, 36, 32 and 20 m at 2, 4, 6, 8 and 10 s. A is ahead at every tabulated time after the common start, and the old "koko ajan" would have been false after 12 s. The maximum 36 m at 6.0 s holds.
- L3-04, new figure ohitus, recomputed from the task text: 10 + 12 + 5.0 = 27 m, t = 6.0 s, car 147 m, oncoming car 120 m, d = 267 m, final speed 29 m/s. The figure's numbers agree with the solution.
- Figure geometry, from the code and one capture of the rendered figure on the existing preview page: in the lorry's frame the lorry stays put, the car's front starts 10 m behind the lorry's rear, and the car's rear ends level with the lorry's front. The 27 m spans front to front. The road part has its own scale; its arrows meet at 147 m of 267 m, front to front as the task defines d. The arrows are labelled as distances. The text description says the same.
- figures.py also changes the text description of ei-kohtaa: its end points 36 m and 80 m at 12 s are right. That figure is not used in the exercise set.
- Hash the same at the start and the end.
