# Drawn-figure frame removed (work queue 52.1, 2026-12-05)
Teacher: "miksi tuo kehys tuossa ympärillä? poista"; "the background should be the same color as the page".
The frame was the shared `article svg` rule (1 px border, 12 px rounding, .4 rem padding, white ground). Now: no border, rounding or padding, the
ground is transparent (the page's `--bg`), a label's white patch (figlib `bg`) takes `--bg` too. Raster figures (an `<image>` in the svg, e.g. the
animated Boyle figure `micro-boyle`, `iso-processes`) have a 3-4 px edge and rounded corners drawn in the picture itself: the svg crops them
(`>image{transform:scale(1.02)}`, overflow hidden). Left as they are: the pictures' own cream tone (246,241,231 against the page's 247,243,236), photographs, the chapter's
hero banner (`fig-hero`). To make those exact the picture files must be re-exported (`/figure-fixes`).
Pictures: `ennen-*` (main) and `jalkeen-*` (this branch), fy3-9 at 1280, 768 and 390 px: `boyle-kuva` (animated), `kaaviot` (vector graphs), `iso` (raster).
