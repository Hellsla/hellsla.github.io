# Pedagogy review: thermal-insulation simulation (71.1 PR 2.5b)

VERDICT: FAIL

Based on the packet, the block text and the four captures (360 and 1280 px, boxes closed and open). I did not run the simulation.

## What works
- One clear question: how do the material and thickness change the cooling. The controls are few (material, d, surroundings, speed).
- The picture carries meaning. Water colour follows T and also shows as a number, and the scale is under the cup. Arrow width follows P. Colour is never alone.
- The explanations sit behind the three named boxes. The text is short, with no wall of text, and the numbers are in LaTeX.
- The "Try the same thickness with every material, then double d" step is a good controlled comparison. The calc box ties to P = kAΔT/d and shows the example calculation.

## Major
1. **The dashed earlier runs are unlabelled.** The comparison is the point of the sim, but a student cannot tell which dashed curve is which material or which d. At 360 px the three curves are also close together near T_out. Fix: put a short LaTeX label at each dashed curve's end (e.g. "foam, 10 mm"), or colour-code the runs and list them in a small legend. Labels on the canvas are allowed.
2. **On a phone the graph is out of sight while the controls are used.** At 360 px the cup, colour scale and graph take about 640 CSS px. Material, d, surroundings and speed come below that, so each change scrolls the graph away from the new run. Fix: put the controls (at least material and d) above the graph or between the cup and the graph, or make the graph sticky. The cup could also be shortened on a narrow screen.
3. **The absolute times do not match the lesson's experiment, and nothing says so where the student sees it.** Still air at 10 mm gives τ = 2.24 h and foam gives 106 min. The lesson's wrapped cup lasts about 50 min (bare cup about 24 min). The model box says real curves are lower, but it is closed and does not say that only ratios (double d, double τ) transfer. Fix: one visible sentence in the lead or howto: "Compare the shapes and ratios with your cup, not the times." Also state that the bare cup cannot be shown here.

## Minor
4. At 1280 px the sim fills only the left 800 px. The right side is empty, and there is a blank band under the colour scale in the cup panel. Widen the graph or use the space (the legend from 1 fits there). The Material and Surroundings selects span the full width, which looks odd.
5. The lead sits under the three closed boxes, after the sim. A student sees the task last. Put the lead above the picture, if the shared template allows.
6. The readout shows τ with no explanation until the calc box is opened. Either add a short hint in the howto ("τ: the time for the temperature difference to fall to 1/e") or leave τ out of the open readout.
7. The layer thickness is a thin outline in the picture. Check that doubling d is visible in the drawing, because the link between d and P needs to be seen.
8. Check that the y-axis rescales for the freezer and Moon cases, since T_out is below the 20 °C axis floor. The captures show only the room.
9. The speed defaults to "fast". A first run should probably be at normal speed so the student sees the cooling happen.

## Checked
Phone and laptop captures, block text, and the activity's fit to the topic (an investigation that needs manipulation: yes). I did not review the lesson's prediction or tasks, which are outside this packet.
