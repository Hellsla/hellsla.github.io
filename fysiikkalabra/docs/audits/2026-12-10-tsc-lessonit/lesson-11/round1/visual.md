VERDICT: FAIL
# Visual review: TSC Lesson 11 · Space Entrepreneurship

I opened all 52 captures: 33 at 390 px (after-390-01..33) and 19 at 1280 px (after-1280-01..19). I also read lesson-11.json, l11-canvas.svg, packet.md and LESSON_TEMPLATE.md.

## Blocking
- [Major] "Cost calculator" table, 390 px (after-390-08, -09) — on a phone the column labels show raw LaTeX: "Quantity $n$", "Price each $p$", "Cost $np$". At 1280 px the same headers render correctly (after-1280-10). Broken notation on the phone, where students do the calculation. Fix: use plain headers ("Quantity", "Price each", "Cost") in lesson-11.json and name n, p in the caption or lead. If the template cannot render maths in a phone row label, report it to the coordinator as a shared defect, but do not leave the raw `$` in this lesson.

## Polish
- [Minor] Figure 1 (fig-canvas, after-390-02, after-1280-01/02) — a clean, restrained, correct diagram: seven numbered boxes, alt text and caption present, nothing clipped. The number badge sits tight against the label ("1Problem") and the labels are small and serif. Pink, blue, amber and green are not explained, but they are decoration only, so this is acceptable. Add a gap of about 8 px between badge and label.
- [Minor] "Today's activities" lists (after-390-14, after-1280-09) — the line breaks leave a "(" at the end of a line and "8 min)" on the next ("guess (" / "(8 min)"). Join the bracket and the time with a non-breaking space, or put the time first.
- [Minor] step2 text — "your lesson 2, 7 or 8 tests" should read "Lesson 2, 7 or 8" like the other lesson references.
- [Minor] Forward references: "You return to the pitch in Lesson 15", "the talk that you give at the end of the course", "In Lesson 12 you read feedback…". These are close to the template's "no promises" rule. They state the course structure rather than a plan, so they may stay if the teacher accepts that. Safer: "The pitch is a first version; improve it today."
- [Minor] The page footer reads "© 2026 Lauri Hellsten". It is shared site chrome, not lesson content, so it is outside this lesson's rules. I mention it only because the template forbids names; it is not a finding against this lesson.

## Template rules
I found no student, teacher or partner names, no logos or photographs, and no external images. The NASA credit is in the sources only. The page has no form and stores nothing. Safety is placed before the steps. Prices and masses are marked as made up. No paragraph is over 120 words. Units are LaTeX with a thin space, EUR is upright, the decimal point is used throughout, and the symbolic-first order is followed in every solution. I rechecked every exercise number (19.50, 14 and 9.5, 0.54, 25 % and 1.5, 10 and 13 per year, 16.00) and all are correct.

## Scores
illustrations 4 · typography 4 · English editorial 4 · accessibility 4

VERDICT: FAIL
