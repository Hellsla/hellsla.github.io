VERDICT: PASS
CONTENT-HASH: 437419b49598389b

## Blocking
(none)

## Polish
- [Minor] stage-tutki-390-3, experiment table header (not changed in this delta) — "$a_x$ (m/s²)" wraps inside the unit, leaving "²)" on its own line — keep the unit unbreakable in the shared table header.
- [Minor] sim-t100-390 and -1280 (not changed in this delta) — the axis title "$t$ (s)" overlaps the last data points near 1,0 s — move the title above the axis end.
- [Minor] inquiry.json `howto` — "$1{,}0\,\text{s}$ näkyy $2{,}5\,\text{s}$:ssa" is terse for S2 readers — optional: "$1{,}0\,\text{s}$ liikettä näytetään $2{,}5\,\text{s}$:ssa."

## Checked
- Captures retaken for this hash (the old ones were stale); contact-2.
- sim-t50-390, sim-t100-390, sim-t100-1280, stage-tutki-390-1 and -3, example-390-2, stage-tarkista-390-1.
- Previous Major fixed: `howto` says *Tavallinen*, matching the "tavallinen" option in the Nopeus menu. Käyttöohje is closed in the captures, so its text was read from the source and diff.
- Acceleration and velocity arrows, the Tulos paragraph and the "simulaation lukemien" wording render correctly.

## Scores
illustrations 5 · typography 4 · Finnish 4 · accessibility 4
