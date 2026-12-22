VERDICT: PASS
CONTENT-HASH: f2aacf5cf388e89c

## Blocking
- none

## Polish
- [Minor] sim-390 — the sticky canvas's lower edge and shadow still touch the first control row; shared component, not this diff — fix in the shared CSS if wanted.
- [Minor] sim-1280 — the Δv panel is much smaller than the canvas and leaves empty space; optional enlargement.

## Checked
- docs/audits/2026-12-20-sim-grafiikka-fy5/fy5-3-ennen-jalkeen.png (before/after at 360, 390 and 1280 px, three states: start, spinning with earlier positions, string cut).
- review/shots/fy5-3-sim-390.png and fy5-3-sim-t25-1280.png.
- Delta covers the simulation's drawing only (sim.js and figures.json). The text, example and exercises are untouched and were not opened.

## Notes
- The new drawing (shaded ice disc, rim, ball and pivot with highlights, softer panel) keeps the project colours: the velocity vectors are blue and Δv is black. The scale bar, the label r and all labels stay LaTeX and legible. The earlier-position markers and the cut-string path read as before. The Δv triangle is unchanged in meaning and has no clipping or overlap. The readout and controls are intact with no overflow.
- The decimal comma in the readout is allowed.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
