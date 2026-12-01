VERDICT: PASS
CONTENT-HASH: e420f4c66711d45b

## Blocking

## Polish
- lesson.md:182 — (carried) `x = x_reading − Δx_sys` assumes a constant offset over the whole range; a short clause would stop a student from correcting a 60 °C reading with an ice-point offset alone.

## Checked
- Delta: inquiry.json exp-3 hint 3 and solution: 0.0850 s → 0.085 s. Ratio 0.525 s / 0.085 s = 6.18 → 6.2, unchanged answer 6.2 (tolerance 0.03); the mistake value 6 (= 0.30/0.05) still lies outside the tolerance.
- The sim's table formats half-ranges under 1 s with `toPrecision(3)` (shows 0.0850), so "the table shows three" stays true, and writing the two-figure value 0.085 now matches the stated reason (uncertain in its second figure).
- Given, Substitution and Answer now use the same value 0.085 s; the readout line (`tx(...,3)`) shows 0,085, consistent.
- Experiment setup unchanged: n = 40 and sys = 0 locked, sat varied; `simState.puoli` and `mean` are the measured keys.
- Hash e420f4c66711d45b (--lang en) is the same at start and end.
