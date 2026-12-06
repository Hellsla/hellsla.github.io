VERDICT: PASS
CONTENT-HASH: 1a0b5a057d0d1bcc
SCOPE: delta added-exercise from c060a083accc6da4 base a8afc1694213

## Blocking

## Polish
- exercises.json fy1-1-L1-11: `kind` still lists "reasoning" although a level 1 task has no reasons; "model" is enough.
- solutions.md fy1-1-L1-11, "Oletukset": one long paragraph of data and ranges; split it into the given values and the realistic ranges.
- 10^4 feedback: "kuusi askelta" is right, but name the cause more plainly ("hius 7·10^-5 m pyöristyy 10^-4 m:ksi, ei 10^-2 m:ksi tai vastaavaksi").

## Checked
- Round 1 findings fixed: the "viisi askelta" feedback is gone; Järkevyys now says six steps (7·10^5), consistent with 10^6.
- Each wrong option has a nameable error with computed consequence: 10^4 (exponent difference four, not six; needs atom 7·10^-9 m), 10^5 (7·10^5 read as 10^5, rounding forgotten), 10^8 (atom taken as 10^-12 m, gives 7·10^7).
- Arithmetic checked: 7·10^-5 : 10^-10 = 7·10^5, mantissa 7 > 3, so 10^6 (R1). Extremes 5·10^-5…10^-4 m and 0,9…1,1·10^-10 m give 4,5·10^5…1,1·10^6, all 10^6 (R2).
- Assumptions (hair 7·10^-5 m, atom 10^-10 m) are defensible and given; level 1 fits (one division plus rounding); distinct from the worked example, L1-04, L1-05 and L1-08.
- Situation first, question last; Finnish reads well; symbols before numbers in the solution.
- Options are short, so they fit 360 px (layout checks green).
