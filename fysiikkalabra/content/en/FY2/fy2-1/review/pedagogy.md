VERDICT: PASS
CONTENT-HASH: aab17f65c772eaca

## Blocking

## Polish
- inquiry.json (exp-1 question) — the investigation only shows that a table's sum is constant, and the model computes the three energies separately, so the result does emerge. But exp-1 is close to "read the E column". Fix: optionally ask for the energy at the bottom (t about 1 s) in the table before the sum question, so the student acts on pred-1 itself.
- inquiry.json (learn, check-1) — the goal "name the forms and recognise which form" is tested by one concept check (nuclear). Radiant and chemical energy, named in the slot clarification, appear only in the table and the torch figure. Fix: let the retrieval or Find-the-error item, or a level 1 exercise, cover a chemical-to-radiant change such as a plant.
- inquiry.json (workload) — the core path has hook, 2 predictions, 2 experiments, data, explain, reflect, example, transfer, 4 checks and exit ticket. It is long for one hour, although retrieval, error and transfer are optional. Fix: mark `data` or `check-kitka` optional so a student can shorten the lesson.
- inquiry.json (check-kitka) — it has only 3 options, while the other choices have 4, and "No energy" is the only misconception distractor. Fix: add a distractor such as "the potential energy alone".
- inquiry.json (exp-1 intro) — "At t = 1.0 s the skateboarder is near the bottom" gives a hint. This is harmless. The capture simState rows (t=4.0, h=1.098) differ from the model-answer values for the slider moments. Fix: a check that the captured t of free playback and the slider moment are the same clock.

## Checked
- Learning path: a student with only the kilo prefix can follow it. The opening question (the bouncing ball) is answered by the data task, the reflection and the explain check.
- Slot goals: the seven forms and conservation are covered with no E_k, E_p or W formulas, so FY2 scope holds.
- Both predictions can be refuted: the experiment tables (981 J constant, and 981 to 143 J mechanical against thermal 838 J) refute the "used up" options. Each wrong option's feedback repairs its misconception.
- The simulation fits the topic: three energies computed separately, a locked friction and h0, and the varied quantity is time.
- Figures: the hero, forms, torch and half-pipe bar figures are legible in the 390 px captures. The option figures for pred-1 do not give the answer away, since each option has one bar chart.
- The worked example has 7 stages, symbolic first, kJ conversion, precision and reasonableness. The solutions in inquiry.json have all the steps.
- Hint ladders and mistake values for the numeric tasks are real (add instead of subtract, wrong unit).
- Exit ticket: tests transformation into thermal energy and "using up", which is the core idea.
- Phone usability: the experiment card, the sim controls and the table fit at 390 px, and nothing is clipped. At 1280 px the sim is beside the experiments.
- Language: the English text and terms agree with the glossary, and the numbers carry LaTeX units. I did not judge the Finnish.
- Hash unchanged at start and end.
