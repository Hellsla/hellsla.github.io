VERDICT: PASS
CONTENT-HASH: c73a2d9029434560

## Blocking
None.

## Polish
- moottori: the pressure in an engine cylinder is not constant in reality. The text says "vakiopaineessa", so this is C.

## Checked
- `rutiini-hash` was the same at the start and the end: c73a2d9029434560.
- Text-only delta, judged from the diff: no number, range, formula or `{{…}}` placeholder changed, so the earlier recomputation of all rows was not repeated.
- "joulina" → "jouleina" in fi and fi-easy (five places each). Every sentence still names the right unit: kPa · 1000 · m³ gives joules, dividing by 1000 gives kilojoules, and kPa·cm³ is not joules.
- The English file is unchanged and says the same.
