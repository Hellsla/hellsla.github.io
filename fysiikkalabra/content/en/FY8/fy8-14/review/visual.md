VERDICT: PASS
CONTENT-HASH: 1df8e8ce2166a8e6

## Blocking

## Polish
- [Minor] sim readout (sim-390, sim-1280) — "Coincidences N = …" still appears both as the slider label and as the first readout line; drop one.
- [Minor] sim canvas (sim-390) — the "y (cm)" tick label "-15" is partly cut at the left edge of the image panel at 390 px in the "after" version; check the left margin of the axis label.
- [Minor] fig rontgen — carried over from the earlier round: the bone shadow in the detector strip is dark while the text calls bone light; add "(negative)" to the caption or aria-label.

## Checked
- Delta: the only text change is the feedback in inquiry.json (the "about a third of the segments" sentence). It now reads "when $N$ was $200$, $32\,\%$". The number and unit are LaTeX, the grammar is fine and the 32 % matches the readout of 33 % in sim-t100-1280. I read it from the diff and did not open its open-state capture.
- fy8-14-ennen-jalkeen.png (360/390/1280 px, all five sim states, before and after): the new rendering (glass-like ring, shadow, soft background) keeps the ring, body, tumour, lines, heat-map and axis labels legible. The colours stay in the palette and the "before" and "after" labels are identical.
- fy8-14-sim-t100-390.png and fy8-14-sim-t100-1280.png (running sim with controls and readout): nothing clipped or overlapping, and controls and readout unchanged.
- I did not open the other captures (figures, example, exercises). The delta does not touch them, and the layout checks in the packet are clean.

## Scores
illustrations 4 · typography 5 · Finnish (English text) 4 · accessibility 4
