VERDICT: FAIL
CONTENT-HASH: edd9d979af5c846d

## Blocking
- [Major] figures.json / lesson figure 8 (review/shots/fy5-16-fig-8-390.png) — after "signal" became "electricity", the two bottom labels overlap: "... → sound" and "sound → ..." print on top of each other ("sounsound") — the energy conversions, the point of the figure, are garbled at every width since the SVG scales — stack each chain on two rows or shorten/reposition the labels in figures.py (e.g. smaller boxes around each half's centre with a line break), regenerate, check 390 px.
- [Major] exercises.json, fy5-16-L2-04, mistake feedback (value 0.225) — "Check whether the reverberation-time drop is larger or smaller than the measured one": a time has no drop, so the student cannot tell what to compare — the only hint for this mistake is garbled — "Check what drop in level the reverberation time refers to. Is it larger or smaller than the measured drop?"

## Polish

## Checked
- Delta: part b of 16-23 (lead sentence, split aligned blocks): open-exercises-L3-1280-5, -6; renders cleanly, no clipping.
- t_ref renaming: open-exercises-1280-6, -7, L2-1280-8, -9; consistent.
- fig-8-390 (label change electricity).
- Mistake feedback: read from the packet diff (strings); no capture shows it.

## Scores
illustrations 2 · typography 4 · Finnish 4 · accessibility 3
