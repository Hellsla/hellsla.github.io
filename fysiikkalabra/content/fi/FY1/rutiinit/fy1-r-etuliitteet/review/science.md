VERDICT: FAIL
CONTENT-HASH: 50c0808159f42509

## Blocking

1. **Implausible value range, mm-m, context `kyna`, range 100–999 mm, all languages** (fi "Kynän pituus on … mm", en "The length of a pen is … mm"). A pen or pencil is about 90–190 mm long. 84 of the 100 rows give over 200 mm, and some reach 999 mm ("a pen 0.999 m long"). Narrow the range to about 100–199 mm, or switch to an object whose length can be 100–999 mm (e.g. "viivain"/ruler, or a table edge).

## Polish

- ms-s, context `salama` 100–999 ms (fi "Salaman ja ukkosen jyrähdyksen väli", en "The gap between a lightning flash and the thunder"): a gap of 0.1–1 s means the lightning struck 34–340 m away. That is possible but unusual; a typical gap is several seconds. Another context, e.g. "kameran suljinaika" (camera shutter time) or "sydämen lyönnin kesto" (duration of a heartbeat), would avoid the odd picture.
- mg-g, context `marja` ("Pienen kuivatun marjan massa", "small dried berry") up to 999 mg: a raisin is about 0.4–0.6 g. 41 rows are above 600 mg, which fits a "small" berry poorly. Suggest an upper bound of about 600 mg.
- samples.json had an empty `sol` for every sample, so I judged the solutions from the template texts with the placeholders filled in.

## Checked

- All 24 hand-computed tests, recomputed with my own prefix factors (m 10⁻³, k 10³, n 10⁻⁹, µ 10⁻⁶). All match.
- All 1800 table rows, recomputed with Decimal and round-half-up: answer, sn (= the given value's sn, trailing zeros kept), every value inside its context range, every error value (×1000, ÷100, ÷10, ÷10⁶) recomputed, no error value within 2 % of its answer. All pass. Every answer is an exact power-of-ten shift, so "tarkka" (value equality) is the right criterion.
- Unit table: the prefixes p…T match SI/MAOL. µ = 10⁻⁶ and n = 10⁻⁹ are correct.
- Context ranges: screw 10–99.9 mm, plate 1–9.99 mm, path/street/bridge 100–999 m, visible light 400–700 nm, UV 100–399 nm, virus 100–300 nm, hair 50–99.9 µm, cell 10–99.9 µm, dust 1–9.99 µm, light gate 10–99.9 ms, reaction time 100–400 ms, tablet and powder dose 100–999 mg. All plausible apart from the items above.
- Every error feedback is true for its trigger in every instance: 'sata' (ratio ≠ 100), 'miljoona', 'kymmenen', 'vaarin-pain' (the larger unit stated correctly in each variant). fi, en and fi-easy say the same.
- Seven steps in each variant and language: symbols first, conversions shown through SI (nm and µm via m), units at every step, and every direction sentence true (m > mm, km > m, µm > nm, mm > µm, s > ms, g > mg; the number gets smaller).
- µ is written `\mu\text{m}` in prose, units are upright, and fi uses decimal commas.
