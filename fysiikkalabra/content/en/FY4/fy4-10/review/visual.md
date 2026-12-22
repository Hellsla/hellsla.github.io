VERDICT: PASS
CONTENT-HASH: 2275d00242a35d74

## Blocking
(none)

## Polish
- [Minor] sim canvas, momentum chart (fy4-10-pari-390, after) — the glossy gradient on the bars makes the lightest p1/p2 bars a little paler than before, so thin near-zero bars are harder to see — keep a minimum bar height or a slightly stronger fill for light bars.
- [Minor] sim canvas, F1/F2 arrows in a collision (fy4-10-pari-390, after) — the two force arrows meet in a white-edged seam in the middle. It reads fine, but the white edge cuts the red shaft — optionally draw the two shafts without the white edge on their inner ends.

## Checked
- Before/after sheet fy4-10-ennen-jalkeen.png: all states (spring, sticky, velcro, explosion; 360, 390 and 1280 px).
- fy4-10-pari-390.png at readable size; fy4-10-koko-360.png.
- Captures fy4-10-sim-390, sim-1280 and sim-t50-390 (en).
- The diff changes only canvas drawing: glossy gliders, steel springs, pads, arrow heads with a white edge, gradient bars, a soft card. Labels, the LaTeX text and the colour convention are unchanged: force red, velocity blue, momentum purple, E_k green, E_p yellow, E_int brown.
- Nothing is clipped at 360, 390 or 1280 px. The readout and controls are unchanged and usable. The arrow tips still mark the vector lengths, and short vectors stay visible.
- Not opened (outside the delta): theory, worked example and exercise captures.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
