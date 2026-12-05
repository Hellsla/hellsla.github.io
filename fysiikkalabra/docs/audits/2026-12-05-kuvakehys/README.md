# Drawn-figure frame removed (work queue 52.1, 2026-12-05)
Teacher: "miksi tuo kehys tuossa ympärillä? poista". The frame was the shared `article svg` rule (1 px border, 12 px rounding, .4 rem padding).
Now removed for every drawn figure; `fy3-9` before (`ennen-*`) and after (`jalkeen-*`) at 1280 and 390 px.
Not removable by CSS: a raster picture (webp) has its own cream backdrop (and some, e.g. iso-processes, a frame drawn in the picture); the white
line-drawing figures keep their white ground, because their labels sit on white patches. A change to the pictures themselves needs `/figure-fixes`.
