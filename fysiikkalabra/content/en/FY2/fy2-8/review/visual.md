VERDICT: PASS
CONTENT-HASH: 739b195ad3ae6cdb

## Blocking
- none

## Polish
- [Minor] content/en/FY2/fy2-8/inquiry.json:116 `model` — one very long paragraph on a phone, longer with the new sentences — split before the temperature-settling and not-to-scale sentences if the box supports paragraphs.
- [Minor] assets/sims/fy2/fy2-8/sim.js thermometer (exp-koe-1-390-1) — at phone width the "+15 °C" scale label crosses the left edge of the thermometer card (older than this change) — widen the card leftwards on narrow canvases.

## Checked
- Delta. Captures: exp-koe-1-390-1 (new experiment intro), stage-tutki-390-1.
- Own 390 px render of the opened model-assumptions box with the new molecule-scale sentences: wraps cleanly, maths renders.
- The Alkutila temperature reset in sim.js changes behaviour only; not exercised.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
