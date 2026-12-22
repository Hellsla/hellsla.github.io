VERDICT: PASS
CONTENT-HASH: e424d13818e4de71

## Blocking
(none)

## Polish
- sim.js (drawing) — at default state the field lines in the simulation are drawn pale (alpha), while in the 10 cm / 400-turn state they are saturated green; the arrowheads on the pale lines are small. The same quantity (field line) looks weaker or stronger by drawing style, not by data. Fix: use one line weight and colour, or tie the change to B explicitly and say so in the howto.
- sim.js (drawing) — with a short, dense coil (l = 10 cm, N = 400) and the probe near the end, the N pole ball covers part of the probe and the current marks pile up at the coil ends. The reading above stays legible, so this is not blocking. Fix: draw the probe above the pole ball, or shift the pole ball a few pixels outward.
- sim.js (drawing) — the pole balls S and N overlap the coil's end turns and the field lines that run through the coil. Fix: put the pole markers a little further out on the axis.

## Checked
- The change is drawing only; the four states (start, I = 0, I = 3 A / N = 400 / l = 10 cm, probe on the left at l = 40 cm), shot at 390 and 1280 px after the change, all show the same numbers as before: B 1,23 / 0,00 / 1,18 / 0,63 mT. The readings match the plotted B(x) circle in every state.
- Colours with meaning (green field, violet current, copper turns, red N / blue S) are named in the legend line under the sim, and the pole letters S and N mean colour is never the only cue.
- At I = 0 the field lines, poles and current marks disappear and B = 0,00 mT: honest model state, and the graph line lies on the axis.
- The pole letters swap when the direction is reversed (l = 40 cm state shows N left, S right), so the oikean käden sääntö can be tested by the student.
- The B(x) graph rescales (0–8 vs 0–16 mT), so the short, strong coil is not clipped; the axis labels stay readable at 390 px.
- 1280 px wide layout: the sim fills the box, the controls and the three named boxes (Käyttöohje, Mallin oletukset, Laskennan selitys) are below it and nothing is clipped.
- Learning path, predictions, experiments (koe-1 and koe-2 can refute their predictions: a 20 → 40 cm coil gives 2,46 → 1,25 mT), the exit ticket and the Finnish text were read in the packet: no blocking finding; the lesson text and inquiry did not change.
- The hash is the same at the start and at the end.
