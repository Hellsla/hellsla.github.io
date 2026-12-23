VERDICT: PASS
CONTENT-HASH: aa654f67d8e181f2

## Blocking

## Polish
- lesson.md:208 — "Pienempi alue ei voi olla epätarkempi, kun … prosenttiosa on sama" also needs the same digit count n (stated in "Miksi pienin sopiva alue") — add "ja numeroiden määrä".
- inquiry.json:125 (koe-1) — "mitä mittarille tapahtuu?": in the model nothing happens to it (136,4 mA fits the 200 mA range, no fuse blows) — drop the question or ask for a comparison with the series reading.
- inquiry.json:262 (koe-3) — the meter is moved to the resistor, but the table has no connection column, so 1,500 and OL could both appear as "2 V" — say that this last reading is only observed, not recorded.
- lesson.md:204 — 0,67 % comes from the rounded limit 0,010 V; the unrounded one gives 0,63 % (and 1,8 % for 20 V) — compute from unrounded limits.
- assets/sims/fy6/fy6-2/sim.js:156 — `ImA` shows 0,10 A on the 10 A range as "100" mA, finer than the display's resolution. No experiment uses that range today.

## Checked
- Round 1's blocking item is fixed: the photo caption (lesson.md:82) now states the voltage range; the condition is also in the en and fi-easy captions, with the same physics.
- The caption agrees with the theory: parallel connection, voltage between the two points, no claim about current ranges.
- Commits since round 1 checked: only the caption changed in the lesson; the simulation and inquiry.json did not.
- Numbers of the simulation, example, siirto, tarkistus-2, virhe and exit ticket recomputed again with my own formulas: agree with lesson-answers.py.
- Simulation code re-read: circuit solution, fuse, OL and polarity right; the 1280 px capture shows 97,8 mA in series, as computed. The browser run of all connections and ranges, and of dragged probes, is from round 1 (code unchanged).
- Each choice item has exactly one correct option; feedback physics is right.
- koe-1 and koe-2 isolate the connection; model limits stated in the model box.
- Virheraja kept apart from total uncertainty; scope inside FY6.
