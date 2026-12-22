VERDICT: PASS
CONTENT-HASH: 3035d9302f5fa8c1

## Blocking
None.

## Polish
- The checks ("Järkevyys") test only the unit. A magnitude check would teach more, e.g. 0,5 A for 1 min is 30 C.

## Checked
- Every hand test and all 600 generated rows (`rutiini.py review`) recomputed from my own formulas with exact decimals (`/tmp/claude-0/s/042844630343/scratchpad/sciA/recomp.py`): answers, significant figures and every error value agree; each error value comes from the mistake its feedback describes.
- `physics_phrases.py` on fi, en and fi-easy: 0 findings.
- Q = It with t in seconds; t = Q/I, then divided by 60. Unit cancellation and the three language versions agree.
- Ranges are realistic: lamp 0,100–0,500 A, charger 0,500–2,00 A; charges 6,00–960 C, times 3,41–165 min.
- Hash 3035d9302f5fa8c1 at the start and the end.
