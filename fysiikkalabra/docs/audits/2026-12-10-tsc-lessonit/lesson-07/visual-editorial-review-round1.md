VERDICT: PASS

## Major
- none

## Minor
- fig-mvp / fig-time at 390 px: text inside the SVGs renders at about 9-11 px against 18 px body text ("8 min", "check", "5 min", the three small header words in Figure 1). Readable but small. Fix: raise the smallest foreignObject font sizes (18 to 22+) or give the narrow "check" bar a label outside the bar.
- fig-mvp: the grey header words "minimum / evidence / growth" above the boxes are not explained by the caption or the alt text and repeat the box content. Remove them, or mention them in the alt text.
- ex4 sol-ex4: the answer shows q = 2.07 L/day and 0.43 L/day (three figures), then says "about 0.4 L" and "2.1 L/day" and "two significant figures". Make the substitution rows carry two figures (2.1; 0.4), or say "rounded at the end".
- ex1..ex6 lead lines: the same sentence "The exercises are practice after the lesson; Exercise 5 is optional." is repeated above all six exercises. Keep it once, in Exercise 1.
- ex4 solution check: "(4.2<4.8)" breaks after the opening bracket at 390 px, leaving "(" at the end of a line. Add a non-breaking join or reword.

## Checked
- 390 px tiles 01, 03, 04, 07, 08, 14; 1280 px tile 05.
- Both figures seen at 390 px (Figure 1 in tile 01, Figure 2 in tile 07) and their SVG source read. Style, palette and strokes are consistent; arrows and the dashed "repeat" loop are clear; nothing is clipped; the time axis is to scale (5, 35, 43, 55).
- The project table (A1-D3) at 390 px reads well as stacked rows. The resources and troubleshooting tables stack cleanly on the phone and show as three columns at 1280 px. No horizontal overflow seen.
- Worked solutions with display maths at 390 px (Exercise 4): aligned rows, nothing clipped.
- Whole text read from the packet: American spelling is consistent ("program"; I found no "programme"). "Litres" is British, which is acceptable. Units are in LaTeX throughout; the decimal is a point. I found no plain number-with-unit in prose.
- Not opened: the other 390 px tiles (02, 05, 06, 09-13, 15-18) and the other 1280 px tiles. I judged them from the packet text.

## Scores
illustrations 4 · typography 4 · English 4 · accessibility 4
