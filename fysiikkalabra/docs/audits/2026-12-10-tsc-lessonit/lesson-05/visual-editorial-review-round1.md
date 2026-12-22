VERDICT: FAIL

## Major
- c-data (Example readings for build C, 390 px, after-390-14..16): the stacked-row labels of the two last columns show raw LaTeX, "Light on? (threshold $400$)" and "(threshold $300$)", with the dollar signs visible; at 1280 px (after-1280-05) the same header renders correctly. Fix: write the threshold in the column headers without LaTeX (plain "threshold 400") or make the mobile data-label render KaTeX in the shared table component.

## Minor
- fig-wiring-a (Figure 2, after-1280-04 and after-390-12): the "GND" label touches the curved outline of the sensor, and the word "sensor" floats detached at the bottom right. Move the leg labels inside the shape or widen it. The figure is small (about 360 px wide at 1280) and its labels are tiny.
- fig-wiring-b (Figure 3): the caption and steps depend on the long and short LED leg, but the figure does not mark them (no "+" or long/short leg). Add a mark at the top, anode end, of the LED. The red 5 V rail stops short of the right branch, so the resistor looks unpowered. The rail is only a schematic, but widening it would be clearer.
- a-code, b-code (after-1280-04, 05): the listings sit in a centred, indented block with a large empty left margin at 1280 px. Left-align them as ordinary code.
- Spelling is mixed: "programme" (a-steps, equipment) next to "program" (code, vocabulary). Use "program" for software throughout; "programme" is the British noun for an event, not software.
- safety: "Wash your hands if you handled wires for a long time" is tacked onto the LED-resistor bullet. Make it its own bullet or drop it.

## Checked
- after-1280-01, 04, 05; contact strips of after-390-01..18, which covered opening, figures 1-3, vocabulary, builds, test log, challenge, exercises, solutions and wrap-up.
- Figure 1 is clear: colours are consistent, the loop is readable and the text is legible at 390 px.
- The three SVGs were judged from the screenshots only; the SVG sources were not opened. The exercise solutions render correctly (aligned rows, units upright with thin space, decimal point) and nothing is clipped or overflowing.

Scores: illustrations 3 · typography 4 · English 4 · accessibility 4
