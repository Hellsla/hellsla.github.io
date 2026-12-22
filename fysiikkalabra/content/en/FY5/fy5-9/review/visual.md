VERDICT: PASS
CONTENT-HASH: bae446f409b96ef9

## Blocking
- none

## Polish
- [Minor] fy5-9-sim-1280 — the fullscreen button covers the top-right "n = 0" counter of the graph panel — move the button or the counter a few pixels (existing layout, not caused by this diff).

## Checked
- Delta (assets/sims/fy5/fy5-9/sim.js): the new backdrop gradient, rail, wall shading and panel edge shadows.
- Opened sim-1280 (initial state): the spring, wall, rail, red force and orange acceleration arrows and the equilibrium line are clear. The new shading is subtle and hides no labels.
- Opened sim-t50-390: the spring is clear, F, a and v are in separate colours, the graph and the energy bar are readable and the controls are unchanged.
- Opened docs/audits/2026-12-19-sim-grafiikka-fy5/fy5-9-ennen-jalkeen.png (360, 390 and 1280 px, spring and pendulum, before and after): the contrast of arrows, labels and curves is the same or better. Nothing is clipped, and the backdrop does not reduce the legibility of the text.
- I did not open the pendulum captures at full size. The audit image covers them. No text or figure changed.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
