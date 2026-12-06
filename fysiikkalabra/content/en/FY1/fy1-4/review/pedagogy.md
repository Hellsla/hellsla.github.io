VERDICT: PASS
CONTENT-HASH: 87a966eb725edd2e

## Blocking
(none)

## Polish
- inquiry.json ennuste-1 / koe-1 — the simulation fits only straight lines, so the broken-line option cannot be tested in it. A broken line has d = 0 by the sim's own measure. The refutation depends on the consecutive slopes (0.2…0.8 m/s) in the feedback, which the student can compute from the prompt. Add a hint in koe-1's intro, or a line in johtopaatos, that the slopes between successive points vary even though the motion is steady.
- inquiry.json ennuste-1, ennuste-2 — the correct options largely restate the question or the criterion ("close to all points, points on both sides"; "the mass of the empty cylinder", when the prompt says the cylinder was weighed too). The prediction is easy, so the commitment carries little risk. Make a wrong option more tempting, for example "the line through the two points farthest apart".
- inquiry.json koe-3 question — the prompt already says "smallest deviation about 5.8 °C" and gives the pattern in the options. Keep it; but say that the pattern is read against the dashed best line, because b is locked at 80 °C and the student's own line is not the best.
- sim — d is called "mean deviation" but is the root-mean-square deviation (explained only in the closed "calc" box). The readout shows decimal commas ("0,30 m/s") in the English page; check the lang file.
- lesson.md — the glossary lacks "linear model" and "fitting a straight line" (the packet says the developer adds them). The Key idea figure `scatter` reuses the prediction-1 data, so it is a second look at the same example; fine, but another dataset would teach more.

## Checked
- Learning path: it covers the slot's goals (graph, fit, linear model, slope, constant term, extrapolation) and answers the Why question. The prerequisites are only fy1-3 error types and axes.
- Experiments 1 and 2 can refute options 3 of ennuste-1 and 1 of ennuste-2. I recomputed d for k = 0.3 (0.758), 0.6 (0.44) and 0.5 (about 0.12); they match the feedback.
- Variable control: only k varies (b locked), then only b; the third data set shows the residual pattern. This is real evidence for "a straight line does not fit".
- Worked example: seven stages, one step each; the kettle data match the line T = 8t + 20 (residuals ≤ 0.8 °C). The reasonableness step checks the interval.
- Find-the-error, interpret (cyclist graph; the figure is needed, and the aria-label gives the points but not the slope), transfer and checks: distractor values (16.7, 0.067, 25, 16, 8.3, 5.5) match the mistakes and each has its own feedback.
- Explain criteria are observable and match the questions. The exit ticket tests slope plus b and the proportionality idea.
- Figures at 390 px: prediction option figures and the sim are legible with colour plus shape. The sim text sits behind closed boxes.
- Workload: 2 predictions, 3 experiments, with the optional items marked; about one lesson, at the top end.
- Not checked: Finnish text (English-language review).
- The hash was the same at the start and the end (87a966eb725edd2e). `reviews.py hash fy1-4` without `--lang en` gave a different value.
