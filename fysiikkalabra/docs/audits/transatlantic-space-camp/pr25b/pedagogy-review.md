# Pedagogy review round 2: thermal-insulation simulation (71.1 PR 2.5b)

VERDICT: PASS

Based on the packet (Round 2), the block text and the re-made running captures at 360 and 1280 px. I did not run the simulation; the freezer and Moon cases are not in the captures.

## Round-1 findings
1. Unlabelled dashed runs: partly fixed. A legend in the graph names each run by material and thickness. All dashed lines share one style, so a student matches curves to legend lines only by reasoning (the steepest curve is the thinnest or most conductive layer). That is a fair thing to ask of a student, but see Polish 1.
2. Controls below the graph on a phone: not changed, accepted as the shared layout, outside this PR.
3. Absolute times against the lesson: fixed. The lead says "Compare shapes and ratios, not times: the bare cup is not shown", and the model box says why. Aluminium is gone, so the "doubling d" step now works with every material.
4. 1280 px: not fixed. The sim fills the left two thirds, there is a blank band under the colour scale, and the Material and Surroundings selects span the full width.
5. The lead is still under the boxes (shared template).
6. τ is still unexplained in the open readout.
7. Doubling d is visible: the layer outline is clearly thicker in the capture.
8. Not verifiable from the captures (freezer and Moon axis).
9. The default speed is still "fast".

## Blocking
None.

## Polish
1. Give the dashed runs different dash patterns or tones, or put the legend order in the same order as the curves at t = 0. At 360 px the legend text also sits over the curves ("Expanded polystyrene, 20 mm" crosses the solid run). Moving the legend outside the plot area, or shrinking it, would help.
2. Check that the y-axis rescales for T_out = -18 °C and -170 °C.
3. Add a few words on τ to the howto ("the time for the temperature difference to fall to 1/e").
4. Use the empty right side at 1280 px (a wider graph) and trim the full-width selects.
5. A first run at normal speed would let the student see the cooling happen.

## Checked
Round-1 list against the round-2 changes, the legend, the lead and howto text, the model and calc boxes, and the 360 and 1280 px running captures. The activity still fits the topic: an investigation with a controlled comparison.
