VERDICT: PASS

## Blocking
(none)

## Polish
- [Minor] fig-timeline (space-timeline.svg) — figure is clear at 390 px (years 18, titles 17, captions 15 user units at about 1:1; not-to-scale stated in the paragraph and caption; alt lists all seven events). The SVG carries `role="presentation"` and a `<title>` while the alt text sits on the block: fine, but the two descriptions should stay in sync if an event is edited.
- [Minor] missions-picture (Figure 4) — the pictogram labels ("A · Startups" etc.) render at about 11 px on a phone, smaller than the 15–17 px of the timeline. Enlarge the label font in mission-pictograms.svg or lay the four pictograms out in a larger scale.
- [Minor] eras — all three era buttons look identical and all columns are visible at once, so "The buttons show or hide an era" has no visible effect or pressed state in the capture. Check that `aria-pressed` styling shows which eras are on.
- [Minor] course (text[1]) and intro (text[1]) — "60-second to 5-minute pitch" and "60-second video" are plain numbers with units. Convert to `$60\,\text{s}$` / `$5\,\text{min}$` if the lint does not exempt hyphenated compounds.
- [Minor] activities, work-activities — the bold sub-headings "Today's activities" use a straight apostrophe, while the body uses curly quotes (“Today’s activities, part 2”). Use ’ throughout.

## Checked
- after-390.png in 9 crops at readable size: opening, ISS photo with credit line and closed "Source and licence", objectives, activity strips, closed Key concepts / Key vocabulary, timeline figure, "Three eras compared" table (stacked row groups with row labels, readable, no horizontal overflow), cards, Figure 4, tasks, six exercises with closed solution boxes, wrap-up, check, closed Sources.
- after-1280.png (opening to the eras table and rover area); the timeline stays a small figure and the eras table fits in three columns.
- Rover photo: both full-page captures show an empty gap where it should be (lazy-loaded image not triggered by the full-page capture). I opened perseverance-selfie.webp from site/pics: it loads, matches the alt text and caption, and its credit line is present. The gap is a capture artefact, not a page defect, but rerun with a scroll if you want proof.
- Source read: all paragraphs are at most about 80 words; numbers with units are LaTeX in the activities, tables and solutions; solutions follow given, principle, symbols, substitution, answer and check. No browser could be launched (Playwright's chromium missing), so no new captures were made.

## Scores
illustrations 4 · typography 4 · Finnish n/a (English page, text natural and consistent) 4 · accessibility 4

Round 2 note: text edits after the science and pedagogy reviews (no figure or layout change; check_layout OK at 360, 390, 768, 1280) do not change this verdict.
