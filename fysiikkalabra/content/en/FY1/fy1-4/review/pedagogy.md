VERDICT: PASS
CONTENT-HASH: 31b2333a8dbfd41e

## Blocking

(none)

## Polish

- inquiry.json `ennuste-1` and `simulaatio` — "mean deviation $d$" is used in the predictions' feedback and the readout. It is really the root-mean-square deviation (the `calc` box says so), and the student meets it only in the experiment. Fix: one short clause when $d$ first appears, for example "the typical distance of a point from the line".
- inquiry.json `koe-3` — the question gives the smallest $d$ (5.8 °C) and the pattern the student should find. The experiment still refutes "it fits", because the student must see the red segments above and below the line. Fix: ask "where are the points relative to the line at the ends and in the middle?" before the choice, so the finding is the student's own.
- inquiry.json `ennuste-2` — the options never ask for the slope, so the prediction is about the intercept only. It works, but a student who guesses "mass of the cylinder" has not yet reasoned from the line. The `justify` field covers this; consider a one-line prompt cue such as "think about what is weighed".
- Workload — two predictions, three experiments, an explain, an error-spotting item, an interpret task, an optional transfer task, 29 exercises, four checks and the exit ticket make a full hour. The optional marks keep it close to one lesson, but `koe-3` and `pohdi` are the first to cut if teachers report overrun.
- lesson.md, Linear model — "constant term" is the page's term for $b$. Check it against the glossary when `vakiotermi` is added (it is not in glossary.json yet, together with "linear model" and "fitting a line").

## Checked

- Learning path: the hook asks which line is best and what the slope means. Predictions 1 and 2, the three experiments and the conclusion answer it, and `pohdi` returns to it. This fits the slot's goals (graph, linear model, slope), with no extras.
- Prediction 1 can be refuted. I recomputed the $d$ values: k = 0.30 gives 0.76 m, 0.50 gives 0.12 m and 0.60 gives 0.44 m. They match the feedback and the conclusion's model answer.
- Prediction 2 can be refuted. With b = 0 and k = 0.80, $d$ is about 61 g, and about 1 g at b ≈ 61 g.
- Locked parameters and the Alkutila / Vakiona / Muutetaan rows are clear in the 1280 px lab capture. The simulation is beside the experiments, and its text sits behind three closed boxes.
- Experiment 3 gives the curved case, so "when a line does not fit" is investigated rather than only stated. The distractors name real misconceptions: size of $d$ alone, "no line passes through all points", and "similar lengths".
- Feedback is gated and each option's feedback repairs its misconception. Wrong options cite the data and do not just restate the answer.
- Worked example: seven stages, one step each. It starts from the definition of the slope, with symbolic work before substitution. Its figure matches the example. The unit and reasonableness stages are complete.
- Prediction figures at 390 px are small but legible, are needed to compare the options, and do not give the answer away. The scatter figure's aria-label states the line, but it sits in the theory stage after the experiments.
- The "Find the error" item and the interpret task (read the grid, then compute) both have misconception-based mistake feedback. The solutions follow the seven steps.
- The exit ticket tests the core ideas (the equation from two points; the meaning of b and proportionality). Finnish and exercises were not judged: this is the English packet, and exercises are reviewed apart from the lesson.
