VERDICT: PASS
CONTENT-HASH: 013a48481176fd63

## Blocking
- none

## Polish
- [Minor] sim-390 (shared component, not this lesson's diff) — in the capture the sticky canvas (`.sim-stick #sim.sim-fits:not(.sim-expanded) #sim-root>.sim-canvas`) is drawn over the top few px of Start and Reset: the rounded tops look flat-cut, with the shadow lying across them. The buttons stay fully legible and tappable (labels, most of the pill visible). Geometry is identical to origin/main (8 px gap in flow), so this is the sticky overlap while the page is scrolled, not an effect of the removed note. Fix, if the teacher wants it, once in templates/site.css (e.g. controls margin-top equal to the canvas shadow, or no shadow when the canvas overlaps); not per lesson.
- [Minor] sim-390 — the removed sentence ("The blue arrows are velocity vectors…") is gone; the lead text below the readout still names the panel ("The panel on the right or below shows how the velocity changes") and the legend labels on the canvas ($\overline{v}$, $\Delta\overline{v}$, $\overline{v}_1$, $\overline{v}_2$) carry the colour meaning, so nothing essential is lost.

## Checked
- fy5-3-sim-390 (opened, plus a 3x crop of the button area) and fy5-3-sim-1280: canvas, $\Delta\overline{v}$ panel, readout (LaTeX, units upright), sliders, speed select, Start/Reset; at 1280 px nothing overlaps. No note paragraph under the readout in either; layout otherwise intact.
- Diff: only sim.js (note line removed), lesson.md and picture re-encodes (teacher-approved figures) changed; a Finnish capture was not separate in the packet, and the overlap comes from the shared stylesheet, so the Finnish page behaves the same.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
