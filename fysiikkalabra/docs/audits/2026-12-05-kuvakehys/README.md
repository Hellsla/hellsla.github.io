# Drawn-figure frame removed (work queue 52.1, 2026-12-05)
Teacher: "miksi tuo kehys tuossa ympärillä? poista". The frame was the shared `article svg` rule (1 px border, 12 px rounding, .4 rem padding).
Now removed for every drawn figure, and their ground is the page colour (`--bg`), labels' white patches too; `fy3-9` before (`ennen-*`) and after (`jalkeen-*`) at 1280 and 390 px.
Not removable by CSS: a raster picture (webp) has its own cream backdrop (and some, e.g. iso-processes, a frame drawn in the picture); the white
A change to the pictures themselves needs `/figure-fixes`.
