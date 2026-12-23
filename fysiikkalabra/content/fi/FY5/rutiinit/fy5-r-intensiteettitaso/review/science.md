VERDICT: PASS
CONTENT-HASH: 6daac9a3015e494e

## Blocking
None.

## Polish
- The reasonableness line gives only 60 dB and 130 dB, and never says that the answer (70–99 dB) should lie between them. One clause would make it a check.

## Checked
- Own code: 8 of 8 hand tests agree; all 580 rows and every error value agree.
- `ei-kymmenta` is lg(I/I₀), `ln` uses the natural logarithm, `milli` leaves mW unconverted (+30 dB) and `ilman-milli` is the value in W/m²; each matches its feedback. The closest is 30 % from the answer.
- I₀ = 1.00·10⁻¹² W/m² is not in the situation, but it is the reference value in the chapter's definition, and the chapter's own tasks omit it too; accepted.
- Inversion I = I₀·10^(L/(10 dB)), mW and W conversions, units and three significant figures are right.
- 60 dB for conversation and about 130 dB for the pain threshold are reasonable.
