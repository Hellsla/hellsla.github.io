VERDICT: PASS
CONTENT-HASH: 50351e834e1caa41

## Blocking
None.

## Polish
- At 360 px the car labels A and E sit half over the track's left edge. This was already so before the change, and the labels stay readable.
- The soft glow under the graph lines slightly blurs the overlap of A and E at t = 4...5 s (case 4). Colour is not alone: the marker shapes (circle and square) and the legend tell the lines apart too.

## Checked
- I read the whole packet: the course goals, the lesson text, all of `inquiry.json` (hook, retrieval, predictions 1-3, simulation boxes, experiments 1-3, the robot data task, the round-trip task, reflection, worked example, error-spotting, transfer task, the three checks), the exit ticket, the sim-spec and the capture list.
- Experiment 1 (case 1, B's velocity from two table rows): the track dots, the arrows and the graph points give the data. The sim shows no velocity numbers, so the answer of 4,0 m/s is not disclosed and prediction 1 stays refutable.
- Experiment 2 (case 2, the same velocity from different start positions): the data comes from the table, and the graph shows parallel lines. I saw no separate case-2 capture, but the drawing code is shared with the cases I did see.
- Experiment 3 (case 3, opposite directions): in the 390 px capture at t = 6 s, A and D meet at 12 m, and the intersection is plain. D's arrow points left and its line falls, so the negative velocity can be seen and read. The "meet" point can be found by the student, so prediction 3 can be refuted.
- The back-and-forth task (case 4, E): in the 1280 px capture at t = 10 s the flat part from 4 to 6 s and the return to 0 are legible. The final marker sits at x = 0 while the path is 16 m, which supports the distance versus displacement point. In the 360 px capture at t = 5 s, E stands still and has no arrow, so standing still and moving look different.
- The new scenery, glow and speed streaks are decorative, quiet and under the data. They do not hide the dots, the arrows or the graph markers. The graph card gives a clear frame. The visible text in the simulation is labels and values only, and the usage, assumptions and calculation text stays behind the three boxes. The lead is under 30 words.
- The later tasks (robot fit, transfer task, checks and exit ticket) do not use the simulation, so the drawing change cannot touch them. Their pedagogy is unchanged: the hints are staged, each common mistake has its own feedback, and the explain criteria are observable. The solutions follow the symbolic-first rule.
- The Finnish, the use of vectors (overline, signed components) and the staged example are unchanged. The hash was the same at the start and at the end.
