VERDICT: PASS
CONTENT-HASH: 650648c0d21ff1a5

## Blocking
None.

## Polish
- fy6-s1: $R_\text{int}$ and $I_\text{sc}$ here, $R_\text{s}$ and $I_\text{k}$ in the chapter on internal resistance (open since the previous report).

## Checked
- Delta since the version passed (62888764831fc4c0, confirmed from git): only commit cd07a27652.
- s2: R_cable is in every formula, given value and rubric detail of parts a–d; no R_k is left in the texts.
- s2 recomputed: 6.0 and 12 Ω, 2.5 A, 10.0 V, 16.7 W; without lamp B 1.76 A, 18.7 W, cable 2.5 W; with lamp C 4.3 A.
- Previous Blocking item fixed: figures.json:10 is now "k": "cable". All four figures drawn again from the code: fy6-s2 shows R_cable, as the texts and its description do; no other label changed and no translation is missing.
- figures.json is not part of the content hash, so the hash is the same as in the FAIL report; the only other change since then is to the reports.
- Hash the same at the start and at the end.
