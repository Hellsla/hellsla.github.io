VERDICT: PASS
CONTENT-HASH: bfd8edee0198af73

## Blocking

## Polish
- [Minor] sim canvas, 390 px — the picture is small, so the sun, clouds and hills in the air scene are tiny. They stay quiet behind the balls and the data, so nothing needs changing. Optional.
- [Minor] sim canvas — the white speed streaks, the pulsing ring on the graph and the glow under the lines appear only while the clock runs, and the stills I opened could not show them. I judged them from the code only: they are drawn in white or the line's own colour, thin, and hidden when idle. Check them once by hand against `prefers-reduced-motion`.

## Checked
- Delta: `sim.js` is a drawing-only change (comments, simulation). Positions still use SY(fallen distance), the colours are unchanged, and the labels are still LaTeX.
- Opened `fy1-6-sim-390`, `fy1-6-sim-1280` and `fy1-6-lab-1280`. The vacuum tube has a tint, metal end caps and reflections, and the balls and the lab floor sit inside it. The scale numbers 0–80 m, the letters A and B and the white graph card with a shadow are all clear. Nothing is clipped or overflowing.
- Opened `fy1-6-exp-exp-3-390-1`, the air scene at t = 4 s: sky, sun, clouds, hills, grass, ball shadows, trail dots with a glow, and a blue velocity arrow with a sharp head on a white edge. The two lines and the dashed law g t read correctly on the graph. The arrows still point down, with length proportional to v.
- Opened `fy1-6-stage-tutki-390-1`. The sim, controls and readout are intact below the canvas, and the table and text layout survived.
- The colour convention holds: velocity blue arrow, A orange, B blue-line markers (the existing pairing of this sim).
- Not opened: the rest of the page, which the diff does not touch (stills only; no motion captures).

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
