VERDICT: PASS
CONTENT-HASH: 9aae0151da4954bd

## Blocking

## Polish
- assets/sims/fy1/fy1-3/sim.js:1047 — `tx()` always writes a decimal comma (`{,}`). The English page therefore shows "2,18 s" and "−0,220 s" in the canvas and readout, while the lesson text uses "2.18 s" (seen in the 1280 px capture). The numbers are correct; this is a notation mismatch — take the decimal separator from the page language.
- lesson.md:216 and the Summary (line 379) — "a cautious uncertainty estimate for the mean" is acceptable (C), because the text says the mean's own uncertainty is smaller. Keep the guardrail wording: half the range is a scatter estimate and is never called the uncertainty of the mean.

## Checked
- One script recomputed all answers with the sim's own model and JS rounding. Hook readings 2.18/2.45/2.68/2.67/2.40 s = the first five sim readings. Exp-1: difference −0.22 s (n=1), +0.076 s (n=5), −0.0005 s (n=40); half the range 0.25/0.25/0.26 s, so "about 0.25 s" holds.
- Exp-2: n=40 mean 2.6995 s, difference 0.2995 s → 0.30 ± 0.05 is right; mistakes 2.7 and 0 are distinct. Exp-3: half ranges 0.085 and 0.525 s, ratio 6.18 → 6.2; the mistake value 6 falls outside the 0.03 tolerance.
- Each experiment locks the right parameters and varies only one. The measured keys (mean, puoli, vir) exist in simState, and all initial values can be set on the sliders.
- Worked example: sum 19.09 s, mean 3.1817 s, Δt 0.12 s, ε 3.77 % → 3.8 %. The interval 3.06–3.30 s excludes only 3.31 s. Rounding follows the stated rule.
- Gross-error item: including 4.31 s moves the mean up 0.19 s and raises the half range from 0.09 to 0.62 s. 3.07 s is 0.05 s below the next result. The outlier wording follows the guardrail.
- Transfer: 5.44 g, and the mistake values 5.6, 27.2, 4.8 and 28 are right. check-2: 2.083 % (whole range 4.17 %). Exit ticket: 19.9 g, Δm 0.1 g, 1.99 %. Ice data: mean 1.5 °C, half range 0.1 °C, ratio 15. The pysähdy 4.4 ± 0.2 s is right.
- Figures: error-types dots give a random mean of 2.41 s and a systematic mean of 2.59 s (+0.19 s), to scale as stated. The example plot's dots, mean line (3.182 s) and bar (3.06–3.30 s) are to scale.
- Definitions (error with sign, positive uncertainty, resolution vs uncertainty, half scale division as a simple case, repeatability/accuracy) match the guardrails and the glossary.
- Sim model t_i = T + Δt_sys + Δt_ran·g_i, with fixed G (sd 0.97) and 0.01 s rounding. It is labelled as model values, and the T known only to the model is stated. The ball animation draws only.
- Exactly one correct option in every choice item, and each distractor's feedback is right. The model answers and the exit ticket agree with the theory.
