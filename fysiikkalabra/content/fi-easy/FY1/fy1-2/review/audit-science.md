VERDICT: PASS
CONTENT-HASH: fa1c061f4d8227f6

## Blocking

## Polish
- inquiry.json:69 (Minor) — "Noin vuorokausi eli kymmeniä tunteja" does not fit the model value 19,7 h well: "kymmeniä tunteja" suggests at least 20 h, and it is not the same as one day. The option is still the only right one — "Vajaa vuorokausi, noin 20 tuntia".
- exit-ticket.json:8 (Minor) — 0,50 mm (two significant figures) becomes 500 µm. By the book's own rule (lesson.md:149) that reads as three figures, and nothing here says that a unit conversion keeps the accuracy. The same happens with 4,2 km = 4200 m at lesson.md:124 — one clause there: "Muunnos ei lisää tarkkuutta", or show 5,0·10² µm in the exit ticket.

## Checked
- Read the whole packet: lines 1–300, 301–700, 701–1130, 1131–1554 (last line).
- Recomputed in one script: worked example (4,503·10⁹ km, 4,17 h), siirto 3,236 AU/a, Mercury 3,22 min, Saturn 79 min, and the mistake values; all agree.
- Voyager 2 model from d0 = 119,0 AU and 15,341 km/s: all four table rows, 1.1.2026 (142,2 AU; 19,7 h) and 15.2.2026 (142,6 AU) agree. Solar slowing is about 0,09 km/s, so "noin 0,1" holds.
- The model's limits are stated: constant speed, distance from the Sun and not the Earth (±1 AU, ±8 min), planets on one line, enlarged probe marker. Values are called model values.
- Definitions: quantity, unit, SI base quantities, prefixes, AU, light-year, significant figures.
- Structure table magnitudes, km² conversion and the unit check of s = ct.
- sim.js: scale 3474 km/px, light speed, dates, diameters and semi-major axes; the pace changes only the animation. Read from code, not run in a browser.
- koe-1 and koe-2 set the varied parameter and measure the right keys; captures show 0,0668 AU, 33,4 s and 142 AU, 19,7 h.
- Every choice item has one right option, and the feedback on the wrong ones is physically right.
- Figures: ruler and pencil to scale, prefix ladder, AU figure marked not to scale.

## Scores
- 1 Physics and mathematical correctness: 4 — all numbers and models correct; two small imprecisions.
- 6 Experimental reasoning (physics): 5 — model, source data and measurement are kept apart, with stated limits.
