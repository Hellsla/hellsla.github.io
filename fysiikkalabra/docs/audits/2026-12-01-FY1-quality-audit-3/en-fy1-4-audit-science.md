VERDICT: PASS
CONTENT-HASH: 0dca5b5e4df10101

## Blocking

## Polish
- content/en/FY1/fy1-4/inquiry.json:103 (and lang/en.json:698, "Mean deviation") — Minor (C/B, definitions): $d$ is called "mean deviation", but it is the root-mean-square deviation. The calc box defines it correctly. A student who later meets "mean deviation" (the mean of |e_i|) may confuse the two. Fix: "root-mean-square deviation $d$", or add "(root mean square)" the first time it appears.
- content/en/FY1/fy1-4/inquiry.json:456 — Minor (C): "on the line the errors have already been averaged out" overstates what a fit does. Fix: "on the fitted line the random errors of single points partly cancel".
- content/en/FY1/fy1-4/inquiry.json:94 — Minor (consistency): this feedback extrapolates from the first data point to "≈ 63 g", while the correct option's feedback and the model answer give ≈ 61 g. The difference is the method (a point instead of the line), but a student sees two values for one mass. Fix: end it with "…≈ 63 g, close to the fitted line's 61 g; the line, not one point, gives the value".
- content/en/FY1/fy1-4/lesson.md:303 — Minor (B): "in a mass–volume graph it is the density" holds only for objects of one uniform material, or for the liquid alone in a cylinder-plus-liquid graph. Fix: add "(of one material)".
- assets/sims/fy1/fy1-4/sim.js `tx()` — Minor (consistency): the English sim shows decimal commas ("0,30 m/s", "0,758 m"; screenshot sim-1280), while the text uses decimal points. Fix: pick the separator by the page language in the shared helper.

## Checked
- I recomputed every lesson and inquiry number in one isolated script. Cart: d = 0,758 / 0,122 / 0,436 m at k = 0,30 / 0,50 / 0,60. The best slope through the origin is 0,492 (d 0,119). The segment slopes 0,2…0,5 and s/t 0,60 / 0,40 / 0,53 match.
- Cylinder (k locked at 0,80): d = 61,3 g at b = 0, and the minimum is b = 61,3 g (d 1,2 g). The least-squares line is 0,787 g/ml, 62,3 g.
- Coffee (b = 80 locked): the minimum d is 5,80 °C at k ≈ −1,90. The residuals are + at the ends and − in the middle, both for this line and for the least-squares line.
- Kettle example: k = 8,0 °C/min, b = 20 °C, t = 2,5 min. All residuals are ≤ 0,8 °C (least squares: 7,85 and 20,5). The heat-loss condition is stated.
- The cyclist task gives 15 km/h with the distractors 16,7 and 0,067. Transfer: 20 d (distractors 25, 16). Check 3: 7,0 h (8,3, 5,5). The exit ticket gives 1,5 m/s and 2,0 m.
- The figures' pixel coordinates reproduce their stated numbers: the scatter points and the line 0,5 t, the slope figure 0,5x + 1 with P₁ (2,2) and P₂ (8,5), the kettle points and the 2,5 min marker, and the cyclist line from 5 km with slope 15.
- Every choice item (kertaus, both predictions, the koe-3 question, virhe, check 1, check 2) has exactly one correct option, and each distractor's feedback is right.
- Experiments: each one locks the data set and the parameter it does not vary. The initial states match the screenshots, and simState gives d.
- The guardrails are met: "usually" not on one line, outliers investigated, the origin justified (cart released at s = 0, t = 0), and interpolation and extrapolation distinguished.
- Scope: FY1 linear and graphical models. The least-squares formulas appear only in the optional calc box, marked as not required.

## Scores
- 1 Physics and mathematical correctness: 4/5. Every number recomputes and nothing is taught wrong. There are small term and condition imprecisions (all Minor).
- 6 Experimental reasoning (physics): 5/5. Clearly labelled example data, a fit by minimising d, a curved-data counter-example, and interpolation and extrapolation with their conditions.
