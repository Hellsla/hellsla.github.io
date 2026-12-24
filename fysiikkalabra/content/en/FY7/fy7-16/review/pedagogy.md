VERDICT: PASS
CONTENT-HASH: ec085371f7ca83fb

## Blocking

## Polish
- content/en/FY7/fy7-16/lesson.md:140 — the charger voltage formula sits under "Formula: Attenuation in decibels". NYT: "### Voltage of a wireless charger" there -> UUSI: move the subsection under Key idea, after "Losses in wireless charging".
- lesson.md:18 — one paragraph of about 170 words. NYT: "...only a few millimetres. A thin ferrite sheet is placed behind the coils." -> UUSI: start a new paragraph at "A thin ferrite sheet".
- inquiry.json:271 — the conclusion, a core task, is folded in "More to investigate". NYT: "id": "johtopaatos" without a flag -> UUSI: add "core": true.
- inquiry.json:108 — workload: four predictions, and the prior-knowledge card already says that a changing field drives eddy currents which heat metal. NYT: "ennuste-kattila" core -> UUSI: add "optional": true.
- inquiry.json:441 — check 2 repeats the calculation of the worked example. NYT: "What percentage of the transmitted power reaches the house?" -> UUSI: give that 25 % arrives after 30 km and ask for the attenuation coefficient (answer 0.20 dB/km; update hints, mistakes and solution).

## Checked
- Full read (earlier round) of the pedagogy packet: lesson.md, inquiry.json, exit ticket, sim spec. Exercises not read.
- Delta f60eb315eb..HEAD: koe-1 share column removed, its solution's readout sentence removed, sim.js hides the share line while R1 is locked. No new error: the student now calculates the share.
- Browser (390 px): the share line shows at start, is hidden after experiment 1 "Set up", returns after experiment 2 "Set up".
- Computed (earlier round): e0 and flux, koe-1 share, charging percentages, fibre values, worked example, siirto, check 2, exit ticket.
- Not done: inquiry tests not run.
