VERDICT: PASS
CONTENT-HASH: a93411d4035748e5

## Blocking

## Polish
- [Minor] sim canvas, end of run at 390 px (sim-t100-390) — the long $\overline{v}$ arrow reaches the right edge of the canvas and its label flips to the tail side (logic unchanged, but now the arrow ends flush with the edge) — shorten the velocity arrow scale slightly or leave a 12 px margin.
- [Minor] sim canvas at 390 px — the axis ticks and tick numbers sit very close under the lighter verge strip; fine, but the soft fade makes the $x$ ruler line start a little low; optional.
- [Minor] carried from the previous report: fig strobe divider and serif labels (untouched by this diff).

## Checked
- Delta: only the drawing of sim.js changed (scenery, cart, arrows, graph cards, now-markers).
- Opened: sim-390 (t0), sim-t50-390, sim-t100-390, sim-t50-1280, lab-1280 (sim beside the experiments), and docs/audits/2026-12-18-sim-grafiikka-fy4a/fy4-2-koko-360.png and fy4-2-pari-390.png (before/after).
- Positions, labels ($x$, $t$, $v$, $a$ axes and ticks, ruler) and readout texts are in the same places as before; the graph cards, glow and halos do not hide the curve, points or tangent; the velocity arrow is blue and the acceleration arrow orange; the ghost carts and the cart read clearly at 360 and 390 px; the layout (controls, readout) is unchanged.
- Not reopened: the figures and the rest of the page (outside the diff).

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
