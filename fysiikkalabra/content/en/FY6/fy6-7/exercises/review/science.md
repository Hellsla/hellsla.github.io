VERDICT: PASS
CONTENT-HASH: 6932f14cbe705ec7

## Blocking
None.

## Polish
- exercises.json:104, solutions.md:246 (L1-09) — the task asks for "the order of magnitude", but the options and the solution give a value (0.060 kWh); by the rule L2-10 uses (factor above about 3 rounds up) the order of magnitude would be 10⁻¹ kWh. The correct option is still the only possible one — ask "About how much electrical energy …"; the Finnish task has the same wording.

## Checked
- Delta, round 1: the packet's diff judged in the context of its task (L1-09); unchanged solutions were not read again, except L2-10 for its order-of-magnitude rule.
- L1-09: 1.2 kW · 0.050 h = 0.060 kWh = 60 Wh, six hundredths of a kilowatt-hour: right. The removed sentence called hundredths the order of magnitude, against L2-10's rule.
- L1-09 has exactly one correct option; the wrong ones (0.0010, 3.6, 60 and 3600 kWh) follow from the errors the solution names.
- Numeric answers and tolerances of the whole set equal the Finnish ones (script comparison); the Finnish solution makes the same statement.
- Hash the same at the start and the end.
