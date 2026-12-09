VERDICT: FAIL
CONTENT-HASH: n/a (audit packet, no lesson hash)

## Blocking
- [Major] sim-running-360.png, graph legend — at 360 px the legend sits on top of the curves and the y axis. "Expanded polystyrene, 20 mm" starts left of the axis and runs over the tick "40" and the solid current run. "Wool felt" and "Expanded polystyrene, 10 mm" cross dashed curves. The legend is the only way to tell the runs apart, and it is hard to read where it overlaps the data. At 1280 px it is clean. Fix: at narrow widths put the legend in rows under the graph (or shorten and shrink the entries and keep them inside the plot area, clear of the axis).

## Polish
- [Minor] Round-1 Blocking 1 is fixed: the calc chain is now separate rows (τ in s, then τ in min) and nothing is clipped at 360 px. The unit style is now `\cdot` everywhere and k reads 0.026.
- [Minor] sim-running-*: the arrows still show doubled heads ("<<", ">>") with tails inside the layer outline. Draw one head per arrow from the outer edge of the layer.
- [Minor] Readout: the comma after "T = 38.3 °C" is bold. t is in minutes and τ in hours, so give them one unit or a note. The calc example says "foam" but the materials are named "Expanded polystyrene". "Moon at night" (howto) vs the control's term: use one.
- [Minor] sim-*-1280: the canvas takes about 55 % of the card width and leaves an empty band to the right and under the colour scale (shared component, outside this PR). The slider shows no min and max values. The howto does not say that runs shorter than 10 min are dropped on purpose.

## Checked
- Opened sim-running-360, sim-running-1280, sim-boxes-open-360 and sim-boxes-open-1280 in full.
- Model box now names the outer air film, the open top, evaporation, the cup wall and radiation, and says to compare shapes and ratios. The lead says the same, and the lead now reads fine under the closed boxes.
- Graph axes carry quantities and units. Solid and dashed runs are named by material and thickness in the legend. Calc text in short rows is readable.
- Alt text and aria were not examined (screenshots only). The simulation source was not opened.

## Scores
illustrations 3 · typography 4 · Finnish n/a (English text, 4) · accessibility 3
