VERDICT: PASS
CONTENT-HASH: 9cb0de34f923201f

## Blocking

## Polish
- [Minor] sim, teräs uppoaa (extra-...-jalkeen-teras-uppoaa-390) — carried from before the change: the blue velocity arrow's head is not visible on the canvas because the arrow runs down past the tank floor and the bench, and its start is beside the cube, not at it. The new bench makes this more noticeable. Draw the arrow from the cube's centre and keep its head inside the tank.
- [Minor] sim, force diagram (carried) — the labels $\overline{G}$ and $\overline{F}_\text{v}$ touch when sinking. The force diagram was not changed, so this was already there.
- [Minor] fig-2 (carried) — the description could say that the arrow shows the coming direction.

## Checked
- Delta: only the drawing code of the simulation changed. Opened the "after" captures at 1280 px (koivu-kelluu, teras-elohopea) and at 390 px (jaa-pidetty, teras-uppoaa, teras-elohopea), the "before" capture teras-uppoaa-390 for comparison, koko-360 (the whole simulation with its controls) and sim-t50-390 (motion frame).
- The tank, cube, rod, labels, force diagram and readout are where they were. The tint over the submerged part of the cube, the water bands and the mercury sheen all read clearly and show the water level and the submerged part better than before. The mercury looks metallic and clearly different from water. The labels stay readable (contrast is fine) and nothing is clipped at 360, 390 or 1280 px.
- Not opened: the other captures. The diff touches no text, formula or figure, and the layout and accessibility checks are clean.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
