VERDICT: PASS
CONTENT-HASH: 0e0ed5e1c4d5d225

## Blocking
None.

## Polish
- The speed lines behind the cars are very faint at 360 px. The arrow carries the direction, so this is harmless.
- At 360 px (t = 5 s, case 4) the A and E markers overlap. That is the physics (the carts are together), and the ring and halo still show both.
- The scenery cloud at the right edge of the 1280 px capture is close to the corner badge. Look again if the scenery gets busier.

## Checked
- I read the whole packet: lesson text, all of inquiry.json (hook, retrieval, three predictions, the sim, three experiments, the robot data task, the back-and-forth task, theory, reflect, error-spotting, transfer task, three checks), the exit ticket and the screenshot list. I did not re-judge exercises.json, which was not changed and is outside the packet's lesson text.
- Captures opened: before and after at 390, 360 and 1280 px (c3 t6, c4 t5, c4 t10), `fy4-1-sim-390.png` and `fy4-1-lab-1280.png`.
- **The new drawing still supports every sim-based activity.**
  - Experiment 1: the track ticks and the graph run to 40 m, so B's 40 m at 10 s fits. The arrows are of different lengths, so B reads as faster. The readout gives x_A and x_B beside the slider.
  - Experiment 2: C's range of 20 to 40 m fits the same axes.
  - Experiment 3: D falls from 30 m to 0 and crosses A at about 12 m at 6 s. The "after" capture shows this and matches the prediction 3 feedback.
  - Case 4 (E): the graph shows the rise to 8 m, the plateau at 4 to 6 s and the fall back to 0 at 10 s, as the task text says.
  - In each case the experiment can refute its prediction, because the evidence appears in the table and in the graph.
- **The sim's own text matches the lesson.** The decimal point in the English sim ("t = 5.0 s", "x = 0.0 m") agrees with the lesson's own numbers ("4.0 m/s", "2.5 m/s", "t = 4.0 s"), so the point is now consistent. The sim's English page should not mix a comma with it.
- The sim readout still carries both position x and distance s, which serves the case 4 task (Δx = 0, s ≠ 0).
- Only labels and values are on the canvas. The usage, assumptions and calculation are behind closed boxes, and the lead is under 30 words.
- Colour never carries meaning alone: letter badges, circle and square markers, and the velocity arrow.
- Layout at 1280 px: the sim sits beside the experiments, with no empty column and no clutter.
- The hash was 0e0ed5e1c4d5d225 at the start and the end (`reviews.py hash fy4-1 --lang en`).
