VERDICT: PASS

## Blocking
(none)

## Polish
- [Minor] print, `.ml-box-1,.ml-box-2` 24 mm: about three handwritten lines for "What I did / What I learned"; every entry page is 35-40 % empty, so 30-32 mm fits without breaking the one-entry-per-page rule. Raise to 30 mm (box-3 to 16 mm).
- [Minor] print p. 1: intro fills ~25 % of the page, then "Your entries" and entry 1 move to p. 2 (75 % blank). Acceptable; optionally `break-after:avoid` on the heading is not needed, but a shorter entry 1 or allowing the heading plus entry on p. 1 would save a sheet.
- [Minor] "Lessons: Lesson 1" is redundant when an entry has one lesson; print still shows it. Hide the row when it only repeats the title.
- [Minor] Mobile 390 px capture only covers the top 900 px; entries, boxes and the 24+/40 px link targets were not seen in a capture (CSS: links min-height 2.5rem = 40 px, pass). Capture a full-page 390 and 360 px shot next time.
- [Minor] Print wrap-up bullets 10 pt with wide letter-spacing look small in the PDF but are legible; keep >= 10 pt.

## Checked
- mission-log-390.png, mission-log-1280.png (top 900 px only), PDF pages 1, 2, 3, 17 (pdftoppm), CSS block 2957-end, fp-card CSS for consistency.
- WCAG 2.2 AA: text --ink-2 #3c4563 and navy on white well above 4.5:1; box border #3c4563 above 3:1; focus-visible 3 px navy outline with 3 px offset (pass); targets 40 px (links, .ml-add-a) exceed 24 px and meet the project 40 px; boxes are aria-hidden and not interactive; grid with 1 column below 720 px, no fixed widths, so 360 px reflow looks safe (README says no horizontal scroll at 5 widths; not seen in a capture).
- Consistency: .ml-entry matches .fp-card (14 px radius, 4 px navy top, white, same line colour); nav chips with active Mission Log clear.
- Print: A4, 14 mm, black rules, boxes 9/24/24/14 mm, no link text/arrows, entries not split, 17 pages one entry each.
- Finnish: page is English (TSC), consistent; "ac-counts" hyphenation is syllable-correct.

## Scores
illustrations n/a · typography 4 · Finnish n/a (English UI) · accessibility 4
