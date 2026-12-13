VERDICT: FAIL
CONTENT-HASH: 36ad4ecc6e1c2b92

## Blocking
1. **ty-v / ruisku: unrealistic volume (A).** With $n=0{,}0100\ldots0{,}0500\,\text{mol}$ and $p=100\ldots300\,\text{kPa}$, the syringe holds 0,082–1,35 L (median 0,44 L). Ordinary syringes are 5–60 mL. Use $n\approx0{,}0005\ldots0{,}002\,\text{mol}$, or another container.
2. **ty-v step 7 (B).** "yksi mooli vie noin 24 L, ja tulos on samassa suhteessa aineenmäärään" is true only near 101 kPa. In the pullo context (300–800 kPa) the volume is 3–8 times smaller than $24\,\text{L}\cdot n$, so the check fails. Add the pressure ratio, as ty-n step 7 does.
3. **rengas (ty-p, ty-n): absolute pressure not said, and values are unlike a real tyre (B).** $pV=nRT$ needs the total pressure. ty-p gives 114–405 kPa (median 211), which is a nearly flat tyre. ty-n uses $p=200\ldots300\,\text{kPa}$, which students know as a gauge reading. Say "kokonaispaine (ilmanpaine mukaan lukien)" and move the ranges (for example ty-p $n\approx3{,}5\ldots5{,}0$; ty-n $p\approx300\ldots350\,\text{kPa}$).

## Polish
- Step 2 says "aineenmäärän" but the question says "ainemäärä". Use the glossary form "ainemäärä" everywhere.

## Checked
- `rutiini-hash` was the same at the start and the end: 36ad4ecc6e1c2b92.
- All 14 tests recomputed in SI ($nRT/(V\cdot10^{-3})/10^{3}$, $nRT/(p\cdot10^{3})\cdot10^{3}$, $p\cdot10^{3}V\cdot10^{-3}/(RT)$, R = 8,31): all agree.
- All 900 rows and all error values recomputed: 0 mismatches. Error models checked by hand. Raw $nRT/V_\text{L}$ already equals $p$ in kPa, so "ei-litroja" (ratio 10⁻³) really means litres were kept while Pa was converted to kPa, as the feedback says. The same holds for ty-v and ty-n (ratios 10⁻³ and 10³). ilman-r ≈ 1/8,31 or 8,3.
- Temperatures are 270–330 K and the gas bottle is up to about 1 MPa: realistic.
- 7 steps, three languages, all error texts. `physics_phrases.py`: 0 hits.
