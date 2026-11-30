VERDICT: PASS
CONTENT-HASH: fa6b1da7736915ff

## Blocking
(none)

## Polish
- inquiry.json exp-1 intro — the goal "calculate a new column 1/V and plot p against it" is met only on paper. The student records three rows and is never told to tick "Plot p as a function of 1/V", although the sim has that option. Add one sentence at the end of the intro: after recording, tick the box and see where the points lie. Then johtopaatos asks about the straight line from something the student has seen.
- inquiry.json johtopaatos prompt — five questions in one explain task (dependence, pV, 1/V graph, model against data, the deviating row). That is a lot for a phone. Split the prompt into two sentences with the order of the criteria, or drop the "why does the simulation follow the law exactly" part into the model answer only.
- exp-1 captures (390 and 1280) — the box "Prediction 1" shows "You have not answered yet: go to the prediction" twice, with identical links, because predictions 1 and 3 both point to exp-1. Label each line with its own prediction title.
- lesson.md "Worked example" — it repeats the hook and reflect numbers (101 kPa to 78 kPa, 0.80 l). A student who has done reflect has already solved it. Use a different quantity in reflect (for example an 0.50 l bag), or leave reflect optional, which it already is.
- inquiry.json pred-2 option 1 feedback — "the zero of the Celsius scale is only the freezing point of water" is a good repair, but it says nothing about why V is proportional to T. Add "the volume is zero at 0 K in the model", with a pointer to the absolute-zero figure.

## Checked
- Learning path: the hook answers itself only after pred-1 and exp-1; the opening question is answered in Key idea and in reflect and the worked example. Prior knowledge (p = F/A, kelvin proportionality, γ of air) is used and tied back in exp-2.
- Predictions can be argued from the micro model. Each wrong option names a real misconception (same p, linear, double effect, Celsius ratio, 1 ml per degree) and its feedback repairs it. Reveal is gated on experiments, and the experiments (volume 50, 25, 100 ml; 20 and 80 °C) can refute them.
- Variable control: exp-1 locks mode and θ, exp-2 locks mode, and each varies one parameter. The measure columns (pV, V/T) show the constant.
- Model values and measurements are kept apart: the sim says it computes from pV/T, and the syringe table is labelled as invented, with one row (30 ml, pV 5430) that really deviates. The distractors match the data.
- Syringe task: it checks the reason (warming), not only the row. The leak option is refuted by pV being larger.
- Example: seven stages, one step each, with a reasonableness check. Exercises, transfer (siirto) and the checks have hints, mistake values and follow-ups. The exit ticket tests the core idea (p2 = 160 kPa).
- Workload: one lesson (two predictions on the core path, two experiments, one data task); retrieval, pred-3, reflect, virhe and siirto are optional.
- Captures: exp-1 at 390 and 1280 px are readable, the sim sits beside the experiments, and the controls and readout are clear. The figure captions and aria-labels give the data without the answer.
- Scope: isochoric and absolute-zero material is brief and matches the central contents. The exercise set was not judged here.
