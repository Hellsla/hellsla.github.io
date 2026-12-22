VERDICT: FAIL
CONTENT-HASH: 3ae45e922d19b8c4

## Blocking
- lesson.md:82 (photo caption) — **B**, unstated condition: "Kun mittapäät asetetaan piirin kahteen kohtaan, mittari … mittaa sen jännitettä" holds only with the selector on a voltage range. On a current range the same contact is the short circuit the chapter warns about just above (and the fault in exercise L3-03). — Fix: "Kun valitsin on jännitealueella ja mittapäät asetetaan piirin kahteen kohtaan, …".

## Polish
- lesson.md:208 — "Pienempi alue ei voi olla epätarkempi, kun … prosenttiosa on sama" also needs the same digit count n (stated in "Miksi pienin sopiva alue") — add "ja numeroiden määrä".
- inquiry.json:125 (koe-1) — "mitä mittarille tapahtuu?": in the model nothing happens to it (136,4 mA fits the 200 mA range, no fuse blows) — drop the question or ask for a comparison with the series reading.
- inquiry.json:262 (koe-3) — the meter is moved to the resistor, but the table has no connection column, so 1,500 and OL could both appear as "2 V" — say that this last reading is only observed, not recorded.
- lesson.md:204 — 0,67 % comes from the rounded limit 0,010 V; the unrounded one gives 0,63 % (and 1,8 % for 20 V) — compute from unrounded limits.
- assets/sims/fy6/fy6-2/sim.js:156 — `ImA` shows 0,10 A on the 10 A range as "100" mA, finer than the display's resolution. No experiment uses that range today.

## Checked
- All numbers of the example, siirto, tarkistus-2, virhe and exit ticket, with their mistake values, recomputed in one script: agree.
- Simulation run in Chromium: 6 connections × 4 ranges with 3 cells and with 1 cell. Readings, OL, fuse and lamp state match my circuit solution (97,8 mA; 1,50, 3,00 and 4,50 V; 136,4 mA; fuse across resistor and battery on 200 mA).
- Dragged probes: reversed probes give −3,00 V and −97,8 mA; both on one wire give 0 and the right message; equal-potential points give the same reading. No page errors.
- The changed assertions in tests/sims/fy6-2.json: the option list gained "ei"; the added ones describe correct physics.
- Model box: ideal cells, constant lamp resistance, meter resistances, fuse and lamp threshold stated.
- koe-1 and koe-2 isolate the connection; simState gives the measured keys.
- Each choice item has exactly one correct option; feedback physics is right.
- Figures: meter connections, current directions and battery polarity right; error-bands to scale.
- Virheraja kept apart from total uncertainty; scope inside FY6.
