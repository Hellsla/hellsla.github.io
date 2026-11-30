VERDICT: FAIL
CONTENT-HASH: 013a48481176fd63

## Blocking
- [Major] fy5-3-sim-390.png (simulation at 390 px) — the canvas's lower edge and shadow overlap the top of the Start and Reset buttons (flat-cut tops in the capture); the stacked "Change of velocity" panel is taller than the canvas box that holds it. The sim.js diff only removed the note paragraph, so the canvas height or the sim's own layout calculation probably no longer fits the stacked narrow layout — controls must never be covered; at 1280 px the layout is fine — fix: make the stacked canvas height include the Δv panel (sim.js size calculation, or the sim-embed container) so the buttons clear it; re-capture sim-390 and check at 360 px.

## Polish
- [Minor] sim lead text — "The panel on the right or below shows how the velocity changes." fine, but the removed note named the colours (blue velocity, black change); the legend is now only implicit (labels $\overline{v}$, $\Delta\overline{v}$ on canvas suffice) — optional.

## Checked
- fy5-3-sim-390.png (cropped and enlarged around the buttons), fy5-3-sim-1280.png, fy5-3-top-390.png, contact-1.png (hero, figures 2–9 thumbnails), fy5-3-fig-6-390.png, fy5-3-fig-9-390.png.
- The re-encoded figure webp files and the four option figures render consistently with the palette (velocity blue, nothing clipped) in the contact sheet; not all remaining captures opened.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
