VERDICT: PASS
CONTENT-HASH: 2dcb121ee258a617

## Blocking
- none

## Polish
- [Minor] sim, "kuulijat liikkuvat" at 390 px (exp-koe-2) — listener B stands directly over the loudspeaker cart and the labels "B" and "A" touch the head or ear ring; unchanged by this diff, so only a note — if cheap, place the listeners slightly further from the centre on a narrow canvas.
- [Minor] sim canvas — the new soft shadow under the picture panel is very faint at 390 px; harmless, no action.

## Checked
- docs/audits/2026-12-19-sim-grafiikka-fy5/fy5-14-ennen-jalkeen.png: every state (rest, moving source, 800 Hz source, moving listeners) before and after at 360, 390 and 1280 px.
- fy5-14-sim-t100-390 and fy5-14-sim-1280: shading, floor gradient, wheels, wavefront bands, graph-paper plot area; all labels, the f-axis and the readout remain legible and unclipped.
- fy5-14-exp-koe-2-390-1: the sim inside the experiment card; layout survived.
- Delta judged from the diff: sim.js is draw-only (gradients, shadows, wheel, a white rim on the velocity arrow). The velocity arrow stays blue and the ear rings orange; no text or colour-convention change. figures.json: approved-figures record only.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
