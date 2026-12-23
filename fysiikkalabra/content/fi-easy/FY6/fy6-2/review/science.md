VERDICT: PASS
CONTENT-HASH: 898610673bef8abe

## Blocking

## Polish
- lesson.md:208 — "Pienempi alue ei voi olla epätarkempi, kun … prosenttiosa on sama" also needs the same number of digits n — add "ja numeroiden määrä".
- inquiry.json:116 (howto) — "Voit valita paikan myös kohdasta *Mittarin kytkentä*. Ne voivat olla sarjassa…": "Ne" has lost its referent — write "Mittapäät voivat olla…".
- inquiry.json:117 (model box) — a blown fuse is also renewed when *Paristoja* is changed — add "tai paristojen määrää".
- inquiry.json:262 (koe-3) — the meter is moved to the resistor, but the table has no connection column, so 1,500 and OL can both appear for 2 V — say that the last reading is only observed.
- assets/sims/fy6/fy6-2/sim.js:156, `ImA` — on the 10 A range 0,10 A is exported as "100" mA, finer than the resolution; unused in the guided experiments.

## Checked
- Round 1 blocker resolved, lesson.md:64: "Tällaista virtatietä, joka ohittaa osan, sanotaan oikosuluksi." "Tällaista" points to the path just described: a low-resistance meter across the lamp that takes nearly all the current. A voltmeter's parallel path is no longer included.
- Same meaning as the Finnish lesson.md:64; the condition need not be repeated in the sentence.
- Consistent with the other uses of "oikosulku": lesson.md:87 and 218, inquiry.json:444 and 448, and with the voltmeter's parallel path in the tarkistus-3 model answer.
- The diff against the round 1 version (hash 5b806cea5f9d337c, confirmed from the commit) is this one word in lesson.md; inquiry.json, the simulation, figures and answers are unchanged.
- Carried from round 1, not rerun: recomputed answers, simulation readings, experiments, options and feedback, figures, scope.
