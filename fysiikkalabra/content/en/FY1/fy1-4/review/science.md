VERDICT: PASS
CONTENT-HASH: 0f8f6e6c0ae3323c

## Blocking

## Polish
- inquiry.json:249 (johtopaatos, new criterion 5): this criterion asks about experiment 3, but the prompt asks only how the line was found and what it tells about the trolley and the measuring cylinder. koe-3 is in `after`, so "on the basis of your tables" covers it only loosely. Fix: add one question to the prompt, e.g. "Did the line fit in experiment 3?"
- inquiry.json:243 (johtopaatos model): "the deviations cancelled each other" holds exactly only for koe-2, where b is free. At the best k with b = 0 (koe-1) the residuals sum to +0.11 m. Write "roughly cancelled each other".

## Checked
- Delta only: the calc box now reads "mean (root-mean-square) deviation", which settles my earlier polish point. The formula is unchanged and correct.
- Conclusion model answer recomputed from the sim's DS data. koe-1: best k = 0.49 m/s, d = 0.119 m; d(0.30) = 0.758 m and d(0.60) = 0.436 m; residual signs + − + + − −, so 3 above and 3 below. koe-2 (k = 0.80 g/ml): d(b = 0) = 61.3 g; best b = 61.5 g with d = 1.23 g; residual signs + − + − + −, so 3 and 3. "Roughly equal numbers above and below" is true for both.
- koe-3 (b = 80 °C locked): the smallest d is 5.80 °C at k = −1.90 °C/min. The residuals (+10.0, −0.9, −5.7, −6.2, −3.7, +0.9, +7.0) lie above the line at the ends and below it in the middle, as the new text and criterion 5 say. The conclusion that the relationship is curved is right.
- Worked example: the KETTLE points' residuals from T = 8.0t + 20 are +0.8, −0.1, +0.5, −0.2, +0.4, −0.4 °C, so 3 above and 3 below. The new "roughly equal numbers above and below it" is correct.
- kuvaajasta model: "relative uncertainty" replaces "relative error". The 1/10 scaling with Δx is unchanged and correct, and the term follows the guardrails.
- lesson.md Linear model: the paragraph split changes no claim. Interpolation, extrapolation and the systematic-curvature criterion still agree with koe-3. The pysahdy now names U and the load x, and its answer is unchanged and correct.
- Hash 0f8f6e6c0ae3323c at start and end.
