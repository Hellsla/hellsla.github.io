VERDICT: FAIL
CONTENT-HASH: 0e6bb3fd1d148101

## Blocking
- **A, mp-kok step 6 (fi, en, fi-easy, all 300 rows).** "Annetuissa arvoissa on 3 merkitsevää numeroa" is false: the given $p_0=101{,}3\,\text{kPa}$ has four, and it is listed in step 1. Fix: name the values that limit the answer, for example "Punnuksen massassa ja männän pinta-alassa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}." The answers themselves need no change.

## Polish
- `mp-kok-ei-muunnosta`: converting the area to m² alone gives pascals, which still cannot be added to $p_0$ in kPa. Add "ja paine kilopascaleiksi", as in `mp-lisa-ei-muunnosta`.
- Figure: the $p_0$ arrows stand outside the cylinder, beside its walls. The outside air presses on the piston, so they would be clearer above it.
- mp-kok step 2: pressure "carries" pressure and weight. More exact: the force of the gas on the piston balances the force of the air and the weight.

## Checked
- `rutiini-hash` was the same at the start and the end: 0e6bb3fd1d148101.
- All 12 tests recomputed in SI units: all match.
- All 900 rows recomputed, answers and both error values: 0 mismatches.
- Ranges: mp-kok 108–247 kPa, mp-lisa 1,97–143 kPa, mp-m 0,102–51,0 kg; possible for a cylinder and a syringe.
- `mp-lisa-kerroin-vaarin` (100 times too large) is what 1 cm² = 10⁻⁶ m² gives, so "pinta-alan muunnos meni väärin" is right. The other feedbacks also match their formulas.
- Step 7: mp-kok is true in every row; mp-lisa "korkeintaan samaa suuruusluokkaa" holds up to 143 kPa; mp-m's check returns the given pressure.
- Piston at rest and its mass ignored are stated in mp-kok; in mp-lisa and mp-m the piston's mass cancels.
- Figure symbols $m$, $A$, $p_0$, $p$ agree with the text. fi, en and fi-easy say the same. `physics_phrases.py`: 0 hits.
