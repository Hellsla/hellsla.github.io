VERDICT: PASS
CONTENT-HASH: 52474030a059fa78

## Blocking

## Polish
- lesson.md:206 — "A smaller range cannot be less accurate when … the percentage part of the ranges is the same" also needs the same number of digits n — add "and the number of digits".
- inquiry.json:117 (model box) — a blown fuse is also renewed when *Batteries* is changed — add "or the number of batteries".
- inquiry.json:262 (koe-3) — the table has no connection column, so 1.500 and OL can both appear for the 2 V range — say that the last reading is only observed.
- assets/sims/fy6/fy6-2/sim.js:156, `ImA` — on the 10 A range 0.10 A is exported as "100" mA, finer than the resolution; unused in the experiments.

## Checked
- Only lesson.md:62 changed (ohm and MΩ added, the sentence split); git shows the same: inquiry.json, the simulation and the course pictures are unchanged since my last report.
- The ohm is the right unit of resistance, and 1 MΩ = 10⁶ Ω = 1 000 000 Ω is right, so 10 MΩ = 10 000 000 Ω.
- Resistance as "how strongly the component opposes the current" suits the level; the reference to the chapter on Ohm's law stays, and nothing goes beyond FY6.
- The unit agrees with its later uses in inquiry.json: 15 Ω, 30 Ω, 1.0 Ω, 0.010 Ω and 10 MΩ in the model box.
- Own calculation, 10 MΩ across the 15 Ω lamp at 4.5 V: meter current 0.15 µA against 100 mA in the lamp, reading 1.50 V, so "hardly any current" holds.
- Own calculation, 10 MΩ in series: 0.45 µA and 4.50 V, as lesson.md:64 says; 1.0 Ω ammeter in series: 97.8 mA.
- Carried from the earlier review, not rerun: the other answers, options and feedback, experiments, simulation behaviour, figures.
