VERDICT: PASS
CONTENT-HASH: 441efd1c3992518f

## Blocking
None.

## Polish
- moottori: the pressure in an engine cylinder is not constant in reality. The text says "vakiopaineessa", so this is C.

## Checked
- `rutiini-hash` was the same at the start and the end: 441efd1c3992518f.
- Blocking 1 is fixed in fi, en and fi-easy. tyo-cm3-ei-muunnoksia now names the unit $\text{kPa}\cdot\text{cm}^{3}$ and the two conversions, and gives no factor.
- Polish done: step 7 of tyo-cm3 now says "joulesta muutamaan sataan jouleen", and the packet gives 1,01–160 J. Step 7 of tyo-dv now says "suoraan verrannollinen … kääntäen verrannollinen", which is correct. Step 7 of tyo-j ("kymmeniä tai satoja joulea") fits 20–600 J.
- kuumailma is now "suuri ilmapussi" at 101 kPa, with 1–9 m³ (104–696 kJ): realistic. The hoyry range of 0,100–0,300 m³ gives 40–270 kJ. Changed test: $900\,\text{kPa}\cdot0{,}300\,\text{m}^{3}=270\,\text{kJ}$. All other tests agree as well.
- New packet: 1 200 rows and all error values recomputed: 0 mismatches. Ratios are unchanged (10³, 10⁻³, 10⁴).
- Three-language check: clean. `physics_phrases.py`: 0 hits.
