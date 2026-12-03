VERDICT: PASS
CONTENT-HASH: e196fb1f00536ae4

## Blocking

(none)

## Polish

- inquiry.json `putoaminen` — the fit task sits in Tutki, but the polynomial fit and $a = 2A$ are taught only in the Teoria section after it. Hint 1 carries the comparison, so the task can be solved. Add a prompt line in the task: "Vertaa polynomia yhtälöön $x = x_0 + v_0 t + \tfrac12 a t^2$", or move the task after Teoria.
- inquiry.json `exp-3` — the question gives the tangent's two points, and the simulation readout already shows $v = 6{,}0\,\text{m/s}$. The student can answer without drawing or reading a tangent. Ask for the slope from the points before the readout is compared, or let the student read the points from the graph.
- lesson.md "Putoamiskiihtyvyyden määrittäminen" — the multiple-exposure gull photo is decorative: the text never ties it to free fall or to a fit. Add a sentence that links it ("Kuvasta voi mitata lokin paikan eri hetkillä") or drop it.
- lesson.md "Järkevyys" step of the example — the display formula `$$...$$` sits inside a sentence. Put the average speed on its own line, and the sentence after it.
- lesson.md "Tulos" step of the example — the paragraph holds significant figures, the exact 60 m and the rejected root together (about 90 words). Split it so the answer stands alone and the rejected root has its own paragraph.

## Checked

- Learning path: the prerequisites (velocity, linear graph, quadratic formula) are retrieved in `prior` and in `pr-nopeus`. The opening question is answered in `johtopaatos` and `check-3` after the student has committed.
- Slot goals are covered and nothing extra is added: tangent, quadratic fit, quadratic equation (in the example) and measuring g.
- Predictions are arguable beforehand. Each wrong option's feedback repairs a named misconception: v = 0 so a = 0, a < 0 means slowing down, and distance proportional to time squared confused with a single second's distance. The experiments can refute them: exp-1 gives 1, 3 and 5 m, exp-2 gives v = 2, 0 and -2 m/s.
- The simulation is justified: the stroboscopic images, the arrows, the tangent and the shaded area all act on the same quantities. The model values are called model values, and the simplifications are stated.
- Workload is one lesson: 3 experiments, 1 data task and 3 checks. The optional ones are marked optional.
- Figures (captures #3-#10) are recognisable, uncluttered and legible at 390 px. Colour is paired with labels and arrow directions. The theory figures give no values that answer the tasks. The fall data points figure shows the points but not the fit coefficient.
- The worked example runs in seven stages, one step each. The quadratic root choice is explained, and a reasonableness check is included.
- Solutions follow the 7-step model, symbolic before numeric. Mistake values match real errors: 4.88 is A without doubling, 10.4 is the single-point formula, 48 m is the rectangle. The exit ticket tests sign, free fall and tangent.
- Finnish and easy-Finnish wording are fine. Units are in LaTeX, and the case after number plus unit is correct.
- Phone: the controls and readout fit in the 390 px captures, and the example is readable stage by stage.
