VERDICT: PASS
CONTENT-HASH: 921e3596eea4bebe

## Blocking
(none)

## Polish
- [Minor] sim canvas, 360/390 px — the spring and the bumper-side details of the carts are small at phone width, and the force arrows cover the carts' lower halves during contact. This is the same as before and is not a regression. Optional fix: draw the force arrow slightly below the carts' centre of mass.
- [Minor] sim canvas, nyt bars at 360 px — the lighter gradient on the p1/p2 bars lowers the contrast of small bars slightly. The bars are still readable. Optional fix: keep the stroke outline at full darkness.

## Checked
- The before/after sheets in docs/audits/2026-12-20-sim-grafiikka-fy4/: fy4-10-ennen-jalkeen.png (all 360, 390 and 1280 px states: start, spring, sticky, bounce, explosion), fy4-10-pari-390.png, fy4-10-koko-360.png and fy4-10-koko-1280.png.
- Captures fy4-10-sim-390.png and fy4-10-sim-1280.png (start state).
- The diff is drawing only. The 1280 px sim capture still fits the page layout, and the opened-state layout was not touched.
- Conventions are kept: force red, velocity blue, momentum violet, all labels in LaTeX with overline vectors, and the legend colours match the bars.
- The new rail, floor and gradient shading do not clip anything. The vector labels stay clear of the carts.
- I did not open the figure captures or the exercise captures, because this delta did not change them.
- Content hash run at the start and at the end: 921e3596eea4bebe both times.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
