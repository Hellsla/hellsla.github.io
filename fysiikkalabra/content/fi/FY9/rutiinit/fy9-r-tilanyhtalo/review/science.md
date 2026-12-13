VERDICT: PASS
CONTENT-HASH: 9fe54dfb6e00d3d6

## Blocking
None.

## Polish
- ty-p / rengas: $n=3{,}00\ldots4{,}00\,\text{mol}$ gives a total pressure of 211–366 kPa (median 275 kPa, about 175 kPa gauge). The low end is an underinflated tyre. $n\approx3{,}5\ldots4{,}2$ would centre it near 320 kPa.

## Checked
- `rutiini-hash` was the same at the start and the end: 9fe54dfb6e00d3d6.
- Blocking 1 is fixed: ruisku became pumppu (a bicycle pump cylinder), with 0,194–0,763 L (median 0,39 L), which is realistic. Changed in fi, en and fi-easy.
- Blocking 2 is fixed: ty-v step 7 now scales by $101\,\text{kPa}/p$, so the check holds for the bottle at 300–800 kPa too. ty-n step 7 now has the same form. Both are in all three languages.
- Blocking 3 is fixed: ty-p and ty-n rengas now say "kokonaispaine (ilmanpaine mukaan lukien)", in all three languages. ty-n uses 250–330 kPa total and gives 2,74–4,69 mol.
- The Polish item is done: "ainemäärä" is used everywhere.
- Changed tests: $0{,}0200\cdot8{,}31\cdot290/105\,000\,\text{m}^{3}=0{,}459\,\text{L}$ and $260\,000\cdot0{,}0300/(8{,}31\cdot300)=3{,}13\,\text{mol}$. All other tests agree as well.
- New packet: 900 rows and all error values recomputed: 0 mismatches. Error ratios are unchanged (10^±3, ≈1/8,3).
- Three-language check: clean. `physics_phrases.py`: 0 hits.
