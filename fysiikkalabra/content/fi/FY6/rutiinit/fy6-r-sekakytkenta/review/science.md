VERDICT: PASS
CONTENT-HASH: 2e6d55e17b6a4ad1

## Blocking
None.

## Polish
- The value of `resistanssi-kaanteis` rounds to R₁ itself in 185 of 300 rows, so a student who answers only R₁ gets the reciprocal feedback. The feedback could also cover forgetting the parallel part.
- "Rinnankytkentä on pienempi kuin kumpikaan haara": say that its *resistance* is smaller.
- Picture: dots at the lower left and upper right corners of the parallel part mark plain corners, not junctions.

## Checked
- Every hand test and all 600 generated rows (`rutiini.py review`) recomputed from my own formulas with exact decimals (`/tmp/claude-0/s/042844630343/scratchpad/sciA/recomp.py`): answers, significant figures and every error value agree; each error value comes from the mistake its feedback describes.
- `physics_phrases.py` on fi, en and fi-easy: 0 findings.
- R = R₁ + R₂R₃/(R₂+R₃) and I = U/R. The picture shows exactly this circuit: R₁ in series, R₂ parallel to R₃, source U.
- Both checks (R > R₁, I < U/R₁) hold in every row. Currents 0,0105–1,04 A are realistic.
- Hash 2e6d55e17b6a4ad1 at the start and the end.
