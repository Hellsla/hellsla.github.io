VERDICT: PASS
CONTENT-HASH: 94f829d48c3c04a2

## Blocking
None.

## Polish
- lesson.md:97 — the formula's label says "Maan pinnalla", but the lesson uses the formula for the Moon, Mars and Jupiter too — "taivaankappaleen pinnalla".

## Checked
- Delta review: read the packet, the changed `howto` and exp-1 `intro` with their neighbours, the formula section and most of sim.js. The rest of the lesson was not reread, and its unchanged exercises and checks were not recomputed.
- The lesson was edited during this review: the packet's version said 70 N in `howto`, which was wrong; the version judged here says 20 N. That number is the only difference between the two (git diff), so the review was redone for it alone.
- "Below 20 N not to scale" is right: only the 3 px floor (sim.js:112) breaks the proportion, at 3 · 750 N/110 = 20.5 N. Drawn lengths in the browser: 16.2 N → 3.00 px (floor), 22.3 N → 3.26 px, 37.1 N → 5.44 px, 98.1 N → 14.39 px, 744 N → 109.12 px; from 22.3 N up all 0.1467 px/N.
- Simulation run on the built Finnish page (its sim.js is identical to the lesson's; the languages share it) at 12 settings, 1–30 kg on all four bodies: G = mg right at all of them.
- "The bar height does not change": true; bars stay 14.4, 32.9, 87.0 and 220 px at every mass, because the scale is m · 24.8 m/s².
- "Read the weight above the bar": each bar has its value above it (98.1 N at 10 kg on Earth in the capture).
- exp-1 still locks the body, varies the mass and records G; 10, 20 and 30 kg lie on the slider.
- Force meter figure's new alt text (G on the left, 2G on the right, twice as long) agrees with the figure. The other lesson.md change ("yksikköineen") is wording only.
- Hash the same before and after writing this final version.
