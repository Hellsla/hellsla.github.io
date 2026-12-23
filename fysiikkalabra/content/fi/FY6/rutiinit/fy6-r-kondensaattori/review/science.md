VERDICT: PASS
CONTENT-HASH: 94b1e130ae386a23

## Blocking
None.

## Polish
- `kapasitanssi-kerto` catches only the product of the bare numbers (mC times V). A student who multiplies and also converts gets only general feedback.

## Checked
- Round 2. All 864 generated rows (`rutiini.py review`) and every hand test recomputed from my own formulas with exact decimals (`/tmp/claude-0/s/042844630343/scratchpad/sciA/recomp2full.py`): 0 mismatches in answers, keys, significant figures or error values.
- `physics_phrases.py` on fi, en and fi-easy: 0 findings.
- Earlier Blocking item fixed: `suurin-jannite` now asks at what voltage the insulator breaks down, not the greatest allowed voltage, so ordinary rounding is right. Question, solution step 1, principle and feedback agree in the three languages.
- µF times V to mC, mC over V to µF, and MV/m times mm to kV: factors right.
- Dielectric strengths 16, 14 and 60 MV/m are the usual table values; capacitances, voltages and thicknesses are realistic.
- All error models produce the listed values and the feedback names the right mistake. No picture.
- Hash 94b1e130ae386a23 at the start and the end.
