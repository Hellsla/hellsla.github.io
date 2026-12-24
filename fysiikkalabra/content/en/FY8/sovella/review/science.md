VERDICT: PASS
CONTENT-HASH: 55f971a8c0634600

## Blocking
None.

## Polish
- figures.py gm_distance alt text: says "A tape measure", but the figure draws dimension lines, no tape measure.
- s3 c (carried): "Find" still names the more uncertain point and leaves out the other cause of uncertainty, unlike the task.
- s3 b tick 4 detail (carried): describes only the fitted line, although the tick also accepts the ratio of two distant points.

## Checked
- Did not read the en packet from end to end: read the whole fi packet, then every en line that differs from it (411 lines), and the English words and alt text of the new figure in figures.json. The remaining lines are identical to fi lines.
- The English says the same physics as the Finnish; numbers, conditions and criteria agree.
- Own script from the task data, mine / task: s1 a 295.9/296 nm, b 1193/1190, d 1107/1107 nm; s2 a 5.594/5.59 MeV, b 3.52/3.5 kg and 83.3/83 %, d 1791/1790 W and 98.5/98 W, e 0.566/0.57 mSv; s3 b 1.31/1.3 cm, d 36.3/36 cm; s4 b 7.163/7.16, c 136.1/136 s; s5 a 3.67/3.7 %, c 3.49/3.5 a. Also s3 d dose rate 0.23 µSv/h, d = 1.27 cm from the 2 and 20 cm points, s4 d 271 s.
- Points equal the criteria sums in every part (84 in all); practice.py check: OK.
- Figure fy8-s3-gm: r runs from the source to the window, d from the window to the effective detection point, r + d from the source to that point, as in R = K/(r + d)² and the solution (axis crossed at r = -d). The rays reach the window, the point is inside the tube, no value of d is given, and the figure says it is not to scale. It shows nothing that the text of part b does not already say.
- Rendered the new figure from figures.py without KaTeX: geometry judged, label layout not. The other figures were judged from their code, not rendered in this round.
- The hash was the same at the start and the end.
