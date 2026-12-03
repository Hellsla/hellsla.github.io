# Visual audit: fy10-leikkiauto (fi), hash 97d5f2025a30c24d (checked at start and end)

## Critical
None.

## Major
None.

## Minor
- investigation.md figure model-v (fig-3-390, page-1280-5): the label v = sqrt(2gh) sits on the curve, whose line touches the top of the label at 1280 px. Proposed: move the label a few px down or right. (Not a redraw; position only.)
- investigation.md figures model-v / model-v2 (fig-3, fig-4): the axes carry the quantity only ($v$, $v^2$, $h$), no unit, while Käsittele tulokset asks students to mark units. The aria-labels do not say "kaaviokuva, ei asteikkoa". Proposed: add "kaavamainen, ei asteikkoa" to the aria-labels; optional unit in the axis label.
- model-v2 (fig-4-390): the dashed grey label v^2 = 2gh is pale on white at 390 px (contrast low, size passes). Proposed: darken the label fill one step.
- investigation.md "Teoriaa lyhyesti": the display equation "mgh = 1/2 mv^2" and its text are inside the tuki O OO box; a long paragraph (about 140 words, "Jos osa energiasta ei näy ... on") sits above the E_k/E_p formula. Proposed: split after "k < 2g" per the 120-word guideline.
- Hero (top-390): the car and track fill the middle third but the scene is small at 390 px (about 130 px tall). Acceptable; no change asked.

## Verified, no finding
- Tables: the only table (Mittaa) is an empty template, shown vertical at 390 px, no overflow; no decimals appear, so no decimal-point issue (checked page-390 and contact-1 #10).
- Setup figure (fig-2): $h$ measured between the car marker and the gate level, $L$ on the strip, labels match the text; no contradiction.
- Formulas (page-390-11, page-1280-5): chains and fractions render, no red source, ΔL/L chain fits 390 px.
- Finnish: fluent, one voice (sinä), terms consistent (lähtökorkeus, linearisoida, kulmakerroin), no AI stacking; a few long sentences in Teoriaa lyhyesti remain correct.

## Checked
top-390, top-1280, fig-1…4-390, contact-1, contact-2, page-390-9, page-390-11, page-1280-5. Others via contact sheets only.

## Scores
figures 4 · typography 5 · Finnish 4 · accessibility 4
