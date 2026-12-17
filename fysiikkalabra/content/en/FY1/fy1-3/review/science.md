VERDICT: PASS
CONTENT-HASH: 2c0d171856777383

## Blocking
(none)

## Polish
- inquiry.json pred-1 option "The mean moves away..." feedback: "the difference of the mean from the true time became smaller as measurements were added" is true for n = 1, 5, 40 but not at every n (the fixed series gives |mean − T| 0.22, 0.085, 0.037, 0.095, 0.076 ... 0.111 at n = 7). Say "over the 40 repeats" or "at n = 1, 5 and 40".
- inquiry.json siirto: 5.44 g is given with three figures, although the lesson's own rule says the uncertainty (scatter of the readings 0.2 g, i.e. about 0.04 g per coin) limits the figures; the answer is a model-task value, so only a remark is needed.
- Lesson "Repeatability and accuracy": "accuracy" is defined by the mean's closeness to the true value; fine at this level (C), but the Finnish term (tarkkuus/oikeellisuus) should be the same one in the glossary entry once added.
- Systematic error, gross error and measurement uncertainty are not yet in glossary.json (packet note); add them.

## Checked
- Recomputed every sim number with the fixed series: n=1 diff −0.22 s; n=40 mean 2.3995 s (|diff| < 0.01), half-range 0.26 s (about 0.25); exp-2 mean at n=40 2.6995 s, diff 0.2995 s; exp-3 half-ranges 0.085 s and 0.525 s, ratio 6.18 = 6.2.
- Hook values (2.18, 2.45, 2.68, 2.67, 2.40 s) match the sim's first readings.
- Worked example: sum 19.09 s, mean 3.1817 s, Δt 0.12 s, ε 3.77 % = 3.8 %; interval 3.06–3.30 s covers five of six; rounding rule applied consistently.
- Figures to scale: error-types dots give means 2.41 s and 2.59 s (shift 0.19 s); example-plot dots, mean and green bar match the data; range-half bar is mean ± half range.
- Gross-error item: mean shift about 0.2 s with the outlier, Δt 0.09 s vs 0.62 s (sevenfold), other numbers right; exactly one correct option; the outlier rule follows the guardrail wording.
- Thermometer data: mean 1.5 °C, half-range 0.1 °C, ratio 15 correct; coin task 5.44 g, mistakes 5.6, 27.2, 4.8, 28 correct; check-2 2.08 %; exit ticket 19.9 g and 1.99 % correct.
- Experiments isolate the varied parameter (n, n, sat) with the others locked; sim adapter and simState keys (mean, puoli, vir) exist; sim states its model and that T is known only in the model.
- Uncertainty vs error vs resolution kept apart; half-range is not called the uncertainty of the mean; systematic error not removed by repeating; scope within FY1 central contents.
