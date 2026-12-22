VERDICT: FAIL

# TSC Lesson 14 visual-editorial review

## Blocking
- [Major] block `why` - "Writers such as Jules Verne imagined travel to the Moon" names a real, identifiable person. The template says no names or identifiable people. Fix: "Novelists of the nineteenth century imagined travel to the Moon long before anyone went there."
- [Major] block `sol-ex4` (answer paragraph) - "the whole talk about 4 hours": number and unit are plain text, and "4" is rendered in KaTeX next to the plain word "hours". The result in the chain is $4.2\,\text{h}$ (two figures, as the text itself says), so "4" contradicts it. Fix: "about $4.2\,\text{h}$".

## Minor (by block id)
- `fig-planner` (l14-story-planner.svg): the text boxes are shifted right of their rects (box 4 by about 17 px, box 5 by 7 px, box 3 by 8 px), so the labels sit off-centre. Align the foreignObject x with the rect x. At 390 px the sub-labels are about 9-10 px, tight but legible. The sentence "numbers show the order..." is a nice touch, but the figure text is KaTeX serif while the page is sans; this is a project convention, no change.
- `fig-labels`: sub-labels are about 10 px at 390 px (legible, small). An empty `foreignObject` at the bottom is dead markup.
- `vocabulary` row "delay": "The radio delay is eight minutes." Plain number and unit, and it disagrees with the 1.28 s / 8.3 min in the lesson. Use "The Moon's radio delay is about $1.3\,\text{s}$."
- `wrapup` lead: "$5\,\text{min}$, then the self-check ($2\,\text{min}$) and the check yourself ($3\,\text{min}$)" starts with a bare number and is unclear (10 min in all?). Fix: "Wrap-up · $10\,\text{min}$: the entry ($5\,\text{min}$), the self-check ($2\,\text{min}$) and the check yourself ($3\,\text{min}$)."
- `sol-ex5` / `ex5`: "Aino" is an invented name but not labelled invented as "Mia" is; "two problems with the lines" should be "with the line". `work-activities` heading "Today's activities, part 2: work" reads oddly; a line break lands before inline maths in the activity strips ("one number (" / "15 min)") at 390 px (shared component).
- 1280 px capture 05-06: the "What you need" card is stretched to the height of the Safety card and leaves a large empty area (shared layout).

## Rule compliance
No logos, no promises, no data collection (the notes say nothing is saved or sent), decimal point used, MAFY sources only, every number with its unit in LaTeX apart from the two items above, model solution for every exercise, safety box bans real names. The footer shows the site-wide author name; it is not lesson content.

## Checked
Opened all 26 screenshots: 15 of after-390-01..15 and 11 of after-1280-01..11. Both SVG sources were read (the figures were seen in 390-01, 390-05, 1280-01 and 1280-03). I did not rerun the checks or the content hash.

## Scores
illustrations 4 · typography 4 · English 4 · accessibility 4
