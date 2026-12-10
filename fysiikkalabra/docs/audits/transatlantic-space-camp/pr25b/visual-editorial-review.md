VERDICT: PASS
CONTENT-HASH: n/a (audit packet, no lesson hash)

## Blocking
(none)

## Polish
- [Minor] sim-running-360: the legend is now short and clear of the y axis and the tick labels, but the last row ("Foam, 10 mm") is still crossed by a dashed curve, and the "Wool felt" row sits very close to one. Both stay readable. For a cleaner result, give the legend a light background or put it in rows under the graph at narrow widths.
- [Minor] sim-running-*: the arrows still show doubled heads with tails inside the layer outline (also in the open-box shots). One head per arrow, drawn from the outer edge of the layer.
- [Minor] sim-*-1280: the canvas fills about 55 % of the card width and leaves an empty band on the right (shared component, outside this PR). The slider shows no min and max values.
- [Minor] Readout: t is in minutes and τ in hours. Either give both one unit or accept it as is.

## Checked
- Opened sim-running-360, sim-running-1280, sim-boxes-open-360 and sim-boxes-open-1280 in full.
- Round-2 Major (legend over the curves and axis at 360 px): mostly fixed. "Foam" shortens the legend, and it no longer overlaps the axis or tick "40". Only the light dashed-curve crossing remains (Polish).
- Readout comma is no longer bold. The howto now says the slider goes up to 15 mm and that runs shorter than 10 min are dropped. "Lunar night" is used consistently. The model box names the air film, the open top, the cup wall and radiation, and says to compare shapes and ratios.
- Calc rows (τ in s, then in min) are not clipped at 360 px. Opened boxes are readable at both widths and nothing overflows.
- Alt text and aria were not examined (screenshots only).

## Scores
illustrations 4 · typography 4 · Finnish n/a (English text, 4) · accessibility 3
