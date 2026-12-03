VERDICT: PASS
CONTENT-HASH: edb82e865e69db38

## Blocking
None.

## Polish
- own-data model answer: Δh = e(k_max − k_min)/2 = 0.210·10⁻³⁴ J·s is given as 0.2. The worked example's Answer says "the uncertainty is rounded up to one significant figure"; rounded up, 0.21 becomes 0.3. Either write "rounded to one significant figure" in the worked example or give (6.6 ± 0.3) in the model. The comparison holds either way.
- The worked example's Reasonableness now says the result agrees "only just, at the edge of the uncertainty". check-1 and the report-write model use the same reported (6.4 ± 0.3) and say plainly that it "agrees". Both are true for the rounded interval 6.1–6.7, and nothing contradicts. A half-sentence in check-1's feedback could link the two ("with the rounded uncertainty").

## Checked
One script recomputed every number:
- **Worked example.** f = c/λ matches the table. The polyfit gives k = 3.964·10⁻¹⁵ V·s, b = −1.341 V, h = 6.351·10⁻³⁴ J·s, k_max = 4.192 and k_min = 3.885 (·10⁻¹⁵ V·s), Δh = 0.246·10⁻³⁴ J·s, a difference of −4.2 % and W = 1.34 eV. The new Reasonableness paragraph is correct: |h_acc − h| = 0.275, which is more than 0.246 and less than 0.3. The extreme lines are not symmetric about the fit (their centre is 4.04, the fit 3.96). Calling it an estimate follows the guardrail. Fit figure: the points and the line agree with the data to within 1–2 px.
- **Spare data.** f runs from 4.54 to 7.59·10¹⁴ Hz, k = 4.10·10⁻¹⁵ V·s, h = 6.566·10⁻³⁴ J·s, Δh = 0.210·10⁻³⁴ J·s, a difference of −0.9 % ("about 1 %") and W = 1.40 eV, which is plausible. The residuals are at most 0.013 V, inside ±0.02 V. The data is labelled invented.
- **check-3.** Mean 405, half range 16, √405 ≈ 20, sample sd 12, 16/√5 ≈ 7. The correct option is now explicitly the spread of one count, and the half range is never called the uncertainty of the mean (guardrail). Exactly one option is correct, and every distractor's feedback is right.
- **pred-peak.** b/700 nm = 4140 K, more than 3695 K. At 3695 K, λ_max = 784 nm, still in the infrared. The prompt now gives the data needed to justify the answer. One option is correct, and the distractors' feedback is right.
- **em-task.** B = 1.169·10⁻³ T, e/m = 1.741·10¹¹ C/kg. The mistakes (0.435 for the diameter, 0.871 without the 2) and the −1 % difference are correct. A 1 mm error in r changes r² by 4.9 %.
- **slit-task.** Δy = 0.758 mm.
- **Station physics.** Checked: r = mv/(eB), 2U = (e/m)B²r², the Helmholtz field, the stopping-voltage and intensity predictions, single-photon interference, Balmer lines, Millikan, the tokamak paragraph, the misconception section and the random/systematic labels.
- **Other.** The axes options of check-2 and their feedback are correct. teacher.md matches the spare data.
- **Hash.** The same at the start and the end.
