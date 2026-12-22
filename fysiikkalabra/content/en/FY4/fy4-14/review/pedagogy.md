VERDICT: PASS
CONTENT-HASH: 7884c2a5adb399ae

## Blocking

(none)

## Polish
- assets/sims/fy4/fy4-14/sim.js (canopy-opening state, 1280 px capture) — the orange acceleration arrow, now longer and brighter, ends right under the h readout and touches the cloud behind it; the readout is harder to read there. Fix: cap the arrow's length in the situation picture or move the readout away from the arrow's column.
- sim.js (360 px capture) — the belly-down skydiver is small (about 100 px wide); the figure is recognisable but the arms and legs are hard to tell apart. Fix: draw the figure slightly larger when the panel is narrow.
- inquiry.json hook — the hook gives "about 200 km/h" and "after about ten seconds"; the model's 60-100 kg jumpers settle at 170-220 km/h, so it matches. Optional: say "wrist computer reading" once more in pred-1 so the student ties the data to the graph.
- inquiry.json pred-3 / exp-2 question — the model shows "five times the weight", while the text and figures use "three times" (explained in the "When the parachute opens" paragraph). Fine, but a short note in exp-2 that the diagram scale is not the simulation's would spare a confused student.

## Checked
- Read the whole packet: lesson text, all 3 predictions, sim, exp-1, exp-2, optional exp-3, conclusion, reflect, example, valitse, siirto, check-1..3, exit ticket (3 questions), sim-spec, force-diagram checklist.
- Learning path follows the slot goals; the opening question is answered in the lesson ("This gives the answer to the question at the start"), after the prediction.
- Predictions can be argued before the evidence; the options' feedback repairs the misconception without restating the answer. The experiments can refute them: exp-1 (varying only the mass) and exp-2 (parachute on and off).
- fbd plan (identify, select, draw): kertaus and check-1 identify; valitse selects with one error per distractor; check-3 is `draw: true` with a model figure; the siirto solution draws the diagram before the equation.
- The worked example has six stages, one step each, and the diagram is before the equation; the sign (a < 0, upward) is explained.
- Sim before/after at 1280 and 390 px, belly down, head first, canopy opening, canopy open, and the 360 px whole simulation: the redraw (sky, clouds, canopy, ringed present point on the graph, white-edged v and a arrows) is legible and teaches. Force red, v blue and a orange are also told apart by symbol and arrow style, not by colour alone. The forces, the labels, the cut arrow and the readouts are unchanged.
- The graph's glow and the ring at the present point make the current moment easy to find during the *slow* opening; the clouds in two layers do not compete with the arrows.
- English: terms (air resistance, terminal velocity) are consistent; decimal point correct.
- Workload: one lesson; the optional items (recap, exp-3, reflect, siirto) are marked optional.
- Content hash is the same at the start and at the end.
