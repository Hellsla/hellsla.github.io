VERDICT: PASS
CONTENT-HASH: 3b2f0c6e70723114

## Blocking
(none)

## Polish
- inquiry.json pred-2 and exp-1 — the prediction hands over 2.5 N at 5 cm, and the sim only computes F = -kx. Doubling is then almost a restatement and the experiment confirms the formula, not emergent physics. Consider asking at a different pair (for example 5 cm → 15 cm), or add a "compare springs A, B, C at the same x, which is stiffer?" step to the core path.
- Sim panel (fy5-8-sim-390.png) — three boxes sit under it: "Assumptions of the model and explanation", "Assumptions of the model" and "How the calculation works". The first looks like a duplicate of the other two. Check that each text appears only once behind its named box.
- inquiry.json hook and pred-3 — the opening question already asks "how much more energy when the compression is doubled", and pred-3 repeats it as a multiple choice. The hook's answer is therefore half-asked twice. This is acceptable because feedback is gated, but a pred-3 with 3 cm → 9 cm (9x) would test transfer more than recall of "squared".
- lesson.md, "Elastic potential energy" — the claim "four triangles fit in the double triangle" is only stated; the figure shows it. Add "see the figure" to tie the paragraph to pinta-ala.
- exp-3 (optional) numeric — k of spring C is read from a single point. This is fine as a check, but its hint 3 gives away the reading. Ask for k from all three readings or from the graph slope.

## Checked
- Learning path: prior (fy5-7 amplitude and equilibrium, Newton III, FY4 spring energy) is recalled. The opening question is answered in Key idea, the theory and reflect. The slot's three goals are all met (F = -kx, k from gradient, E_p = ½kx²) and nothing more is taught.
- Predictions: 3 predictions, each with a misconception-based distractor. Feedback is gated on commitment and names the evidence. Experiments 1 and 2 can refute the predictions.
- Experiments lock the spring and vary x (exp-3 locks x and varies the spring). They have min counts, and the conclusion explain has observable criteria and a model answer in model values.
- Sim at 390 and 1280 px: arrows, graph, readout and slider are legible and nothing is clipped. At 1280 px the sim sits beside the experiment text (wide layout).
- Figures: the hero, direction diagram, hand/spring pair, gradient graph, area diagram, example FBD and the error diagram all have a figure near their paragraph. Force arrows are red and labelled, so colour never works alone. The error diagram's alt text does not give away the answer.
- Worked example: 7 steps (given, principle with FBD, formula, conversion, substitution, result, reasonableness). The diagram comes before the equations and the units are consistent. Distinguishing F from F_v is explained.
- Tarkista: concept, calculation (sign) and a draw-it-yourself FBD with `draw: true` and six observable criteria. The exit ticket tests gradient, energy symmetry and the third-law pair.
- Common misconceptions (F_v vs F, minus sign, energy doubling) are covered in the lesson, in the feedback and in the error-spotting task.
- Workload: about one lesson's worth (3 predictions, 2 core experiments, with the rest optional).
- Exercises and Finnish are not judged here, as the packet states.
