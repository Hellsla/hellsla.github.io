VERDICT: PASS
CONTENT-HASH: 1878c6c10ac43a38

## Blocking

## Polish
- [Minor] fig-5 (V,p graph) — the description could say "schematic, not to scale" (carried over from the previous report).
- [Minor] return-A-390 — the red and blue segments meet at the marker with overlapping halos, so the transition is slightly busy. It stays legible.

## Checked
- Delta: only `sim.js` changed. `bars()` draws the caption only when `done || !returning`. That also removes the earlier Minor, because "heating" no longer shows while the gas cools.
- Opened the coordinator's return-phase captures: en-fy3-11-return-A-1280, return-A-390, return-B-1280 and return-B-390 (mid-return; A = same pressure, B = cool first).
- In all four the bars show no caption and the empty space under them looks natural. The layout, graph, axes with units, work areas (solid for heating, hatched for return), cold-water arrows and the readout are intact, with nothing clipped or overlapping. The readout says "Cycle in progress", which matches the state.
- Earlier I opened sim-t100-1280 and sim-t50-390 (heating, caption "heating" unchanged and correct).
- I did not open the other figure and text captures: the diff touches none of them.

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
