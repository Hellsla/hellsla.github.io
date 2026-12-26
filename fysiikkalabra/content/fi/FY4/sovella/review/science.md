VERDICT: PASS
CONTENT-HASH: 2d24c222012e7b37

## Blocking
None.

## Polish
- solutions.md:403 (s3 e): the calculated speed is called a lower limit ("alaraja"). That holds for this assumption alone; the next two bullets can make the true speed smaller. Say "tämän oletuksen osalta".
- solutions.md:392 (s3 d, Periaate): "vain, kun siihen vaikuttaa voima" is more exact as "vain, kun kokonaisvoima ei ole nolla".
- solutions.md:378 (s3 b): kinetic energy "kuluu peltien rutistumiseen"; it becomes mainly internal energy.

## Checked
- All tasks, rubrics, solutions, answers.py and figures.py read from the packet. Since the last science report git shows one change: the label of G_x in the s1 force diagram moved (figures.py and the SVG in solutions.md). No number, arrow or sentence changed.
- s1 b diagram opened as captured: the label now stands clear of the box beside the tip of its dashed arrow. G down from the centre, N perpendicular to the slope, friction up the slope from the contact face, a down the slope and not drawn as a force. G_x is longer than the friction, G_y as long as N. The components are dashed and the text says they are not extra forces. The c diagram agrees with it (N 704.6 N, friction 21.2 N, G 706.3 N).
- Own script, every answer inside its tolerance: s1 slopes 0.390 and 0.245 m/s², μ 0.030 and 0.045, a₀ 0.449 m/s², μ 0.024; mean drag in run A gives the same shift, 0.006. s2 17.2 m/s, 29.1 N, 13.6 m/s, loss 57 %. s3 7.86 m/s, 13.6 m/s (49 km/h), 4455 N (6.7 times the weight), 158 to 91 kJ, friction impulse at most 2600 N·s (11 %), at most 15.2 m/s; 40 km/h would need μ of 0.50.
- Accepted ranges recomputed (s1 slopes and a₀, s2 with 29 N, s3 with 7.9 m/s): they agree with the rubric.
- Rubric points 19 + 14 + 16 = 49 add up; criteria ask what the tasks ask; other methods accepted. Data marked as simulated or invented. Scope: FY4 only.
- practice.py check OK in the packet. Hash the same at the start and the end.
