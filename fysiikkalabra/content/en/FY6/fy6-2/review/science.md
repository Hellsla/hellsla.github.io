VERDICT: PASS
CONTENT-HASH: 05e6f918aa06f984

## Blocking

## Polish
- lesson.md:206 — "A smaller range cannot be less accurate when … the percentage part of the ranges is the same" also needs the same number of digits n, as the section "Why the smallest suitable range" says — add "and the number of digits".
- inquiry.json:117 (model box) — a blown fuse is also renewed when *Batteries* is changed (meter across the resistor, 200 mA: fuse blown at three batteries, 181.8 mA at two) — add "or the number of batteries".
- inquiry.json:262 (koe-3) — the meter is moved to the resistor, but the table has no connection column, so 1.500 and OL can both appear for the 2 V range — say that the last reading is observed, not recorded.
- assets/sims/fy6/fy6-2/sim.js, `ImA` — on the 10 A range a display of 0.10 A is exported as "100" mA, finer than the resolution. No guided experiment uses it (koe-1 locks 200 mA).

## Checked
- Own script: series 97.8 mA; lamp 1.50 V; voltmeter in series 4.50 V; ammeter across the lamp 136.4 mA (lamp 1.24 mW, dark, no fuse); across the resistor 272.7 mA (fuse).
- Own script: example 0.0275 and 0.0095 V; siirto 152 % (mistakes 2, 17); tarkistus-2 6.23 mV (4.23, 24.23); virhe 0.05 V; exit ticket 0.035 V.
- English preview run in the browser: all 6 connections × 4 ranges × 1–3 batteries agree with the circuit model, with a decimal point.
- Probes dragged: reversed across the lamp gives −1.50 V; both on one wire gives "no voltage between them"; a probe in the air gives "not connected".
- New how-to text (dragging, negative reading) and the value "not connected" match the simulation; the English sim strings are right.
- Photo caption now states the voltage range, so the parallel claim holds.
- Every choice item has exactly one correct option, and the feedback physics is right.
- koe-1 and koe-2 lock range and batteries and vary only the connection.
- Connection figures: topology, polarity and current directions right; error-bands figure to scale.
- Short circuit, error limit versus total uncertainty, and the model's limits are stated correctly; scope inside FY6.
