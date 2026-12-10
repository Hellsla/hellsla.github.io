VERDICT: FAIL
CONTENT-HASH: n/a (the packet gives none; reviewed the packet and the after-390 and after-1280 captures as supplied)

## Blocking
- [Major] fig-claim (l13-claim-evidence.svg, line `foreignObject y="388"`; after-390-01, after-1280-01) — the footnote "example values from a practice test" sits at y 388-418, but the "limit" box runs to y 400, so the box border cuts through the text. It is visible at both widths and looks like a rendering bug in the first figure the student sees. — Fix: move the footnote below the box (y 404, viewBox height 440), or delete it, since the caption already says "example values".

## Polish
- [Minor] fig-bars (l13-example-bars.svg; after-1280-04) — the dashed gridline at 15 runs through the "13.5 K" label above the bare bar, and the footnote "example values; the axis starts at 0" sits close under the category labels. Fix: give the value labels a background fill or shift the label; add 8-10 px of space above the footnote.
- [Minor] activities cards (after-1280-01, after-1280-05) — the line breaks after the opening bracket: "(" then "6 min)". The `$6\,\text{min}$` is a separate inline block. Fix: use a non-breaking space or bind the bracket to the number (shared component).
- [Minor] sharing table (after-390-10) — "$5$ students" shows the numeral in the maths font next to sans text. This is the project convention for numbers, so no change is asked; it is noted for consistency only.
- [Minor] vocabulary, "limit" row — "A limit: we repeated nothing." is slightly odd English for a B1 reader. Fix: "A limit: we tried each cup only once."
- [Minor] site footer (after-390-18, after-1280-11) — "© 2026 Lauri Hellsten" is a person's name. It is the shared template and not lesson text, so it is outside this lesson's scope. If the "no names of people" rule covers the whole page, raise it with the template owner.

## Checked
- All 18 captures at 390 px (after-390-01..18) and all 11 at 1280 px (after-1280-01..11) were opened.
- Both figures were inspected in the captures and in their SVG source: Figure 1 (claim, evidence, limit) and Figure 2 (bar chart).
- Figure 2: the axis starts at 0, the units are in the title and on the bars, and the example values are labelled. The palette is consistent and nothing is misleading.
- Maths and typography: units are upright with a thin space and every number is in LaTeX. The aligned blocks in Exercises 2, 4 and 6 and in the check answers render cleanly with no clipping at 390 px. The `\cdot`, fraction and subscript rendering is correct.
- The tables (scaffold, example, vocabulary, checklist, sharing) are readable on a phone, with no horizontal overflow.
- No people, logos (apart from the site brand), promises or data collection in the lesson text. "This page does not save or send anything" is stated. The safety lines tell students to keep personal details and people out of pictures. The reference in Exercise 5 uses made-up details (example.org).
- The text uses no outside facts, and its sources note says so.

## Scores
illustrations 3 · typography 5 · Finnish n/a (English page; English clear and level-appropriate, 5) · accessibility 4
