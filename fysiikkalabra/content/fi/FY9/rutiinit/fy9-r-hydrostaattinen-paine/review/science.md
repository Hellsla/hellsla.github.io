VERDICT: PASS
CONTENT-HASH: 8f5b79c4bdc4caf8

## Blocking
None.

## Polish
- hp-kpa step 7: "koska syvyys on vain joitakin metrejä". The petrol tank (0,2–0,6 m) and the cooking-oil contexts (0,2–0,4 m) are decimetres, not metres. "enintään muutaman metrin" would fit every context. The physics is right: the maximum is 35,3 kPa, below 101 kPa.

## Checked
- `rutiini-hash` was the same at the start and the end: 8f5b79c4bdc4caf8.
- This template passed in round 1. The developer took up the round 1 Polish items, so I checked the changes. The bensiini sentence is now clear in fi, en and fi-easy. Step 7 now says "pienempi kuin ilmanpaine", in all three languages. The torni wording is correct. The meri range is 5,00–40,0 m (50–404 kPa) and the sukellusvene range is 100–400 kPa (9,9–40 m).
- Changed tests recomputed: $1030\cdot9{,}81\cdot40{,}0\,\text{Pa}=404\,\text{kPa}$ and $400\,000/(1030\cdot9{,}81)=39{,}6\,\text{m}$. All other tests agree as well.
- New packet: 900 rows and all error values recomputed: 0 mismatches. Error ratios are unchanged (≈1/9,8; 10³; 10⁻³).
- Three-language check: clean. `physics_phrases.py`: 0 hits.
