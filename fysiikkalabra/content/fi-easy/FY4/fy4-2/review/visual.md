VERDICT: PASS
CONTENT-HASH: f4adde8cf3dd2c24

## Blocking

## Polish
- [Minor] sim-t100-390 — at the end of the run (v = 12 m/s) the blue velocity arrow runs to the right edge of the canvas and its label $\overline{v}$ sits at the tail, not at the tip; the arrow looks cut off — shorten the maximum length or keep the label inside the tip as in the other states.
- [Minor] sim-390 — the closed box "Mallin oletukset ja selitys" and the boxes "Käyttöohje · Mallin oletukset · Laskennan selitys" repeat the same names (shared component, as in the previous report).
- [Minor] sim-390 — the glow ring at the present point on the (t,x) graph overlaps the "0" tick label at t = 0 (the same overlap was there before); optional.

## Checked
- sim-390 (initial), sim-t50-390 and sim-t100-390 (running states paused), sim-t50-1280.
- docs/audits/2026-12-18-sim-grafiikka-fy4a/fy4-2-koko-360.png (before/after at 360 px, initial state).
- Delta: only the drawing (scenery, cart, arrows, graph cards, glows) changed; the positions, labels and texts are the same as before. The canvas labels stay LaTeX and readable; v blue, a orange, colours unchanged; the graph cards and glows do not hide data; the ghost carts, the speed streaks and the cart are legible at 360 and 390 px; no clipping or overflow at 360, 390 or 1280 px. The rest of the page is unchanged (the diff does not touch the lesson text; figures.json is only noted as teacher-approved).

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
