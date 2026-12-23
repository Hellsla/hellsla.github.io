VERDICT: PASS
CONTENT-HASH: 1ef5f890f0cc72ae

## Blocking

## Polish
- inquiry.json `virhe`, the right option's feedback — "kaikilla LEDeillä noin 0,1 V pienempi": the data give 0,06–0,12 V — write "0,06–0,12 V pienempi".
- inquiry.json `simulaatio` `model` and the `koe-2` solution — "kuten oikeissa LEDeissä" is unconditional, while lesson.md says the difference is no general value — write "kuten monissa oikeissa LEDeissä".

## Checked
- Read in full: lesson.md, inquiry.json. Not read again: lesson-answers.py, sim.js and exit-ticket.json; the git diff shows no change in them since the last PASS, which covered them.
- New since the last PASS: the points of the group's graph (`ryhma`, check 2), and a word joiner in "Graphical Analysis Pro -ohjelma". No number of the text changed.
- `ryhma` graph viewed: points 630, 605, 560, 490, 450 and 405 nm. Their deviations from the line sum to zero, also weighted with f, so the drawn line is their least-squares line. It passes the grid crossings (4,6; 1,80) and (7,0; 2,80) that the hint and the solution use: h = 6,675 · 10⁻³⁴ J s.
- Six-LED fit recomputed: 4,054 · 10⁻¹⁵ V s, −0,050 V, h = 6,494 · 10⁻³⁴ J s.
- Experiment currents recomputed from the model equation: 17,8, 13,9, 11,1, 0,11, 0 and 0 mA at 2,20 V; the red LED's values and U_k = 1,880 V agree.
- Worked example 6,5148 · 10⁻³⁴ J s, −1,7 %; transfer 953,8 nm.
- The other figures viewed: bands, spectra, I–U curves and the fit agree with the text.
- One right option in each choice; each experiment varies one parameter.
- Hash the same at start and end.
