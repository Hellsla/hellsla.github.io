VERDICT: PASS
CONTENT-HASH: 289d87956b6d5e10

## Blocking
- none

## Polish
- [Minor] content/fi-easy/FY2/fy2-8/inquiry.json:116 `model` — one very long paragraph on a phone, longer with the new sentences — split before the temperature-settling and not-to-scale sentences if the box supports paragraphs.
- [Minor] content/fi-easy/FY2/fy2-8/inquiry.json:116 `model` — "promillea" is not explained for S2 readers — add "(promille on tuhannesosa)".
- [Minor] assets/sims/fy2/fy2-8/sim.js thermometer (exp-koe-1-390-1) — at phone width the "+15 °C" scale label crosses the left edge of the thermometer card (older than this change) — widen the card leftwards on narrow canvases.

## Checked
- Delta. Captures: exp-koe-1-390-1 (new experiment intro).
- Own 390 px render of the opened model-assumptions box with the new molecule-scale sentences: wraps cleanly, maths renders.
- The Alkutila temperature reset in sim.js changes behaviour only; not exercised.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
