VERDICT: PASS

# Lesson 4 visual review, round 2 (390 and 1280 px)

## Findings
1. [Minor] team-of-teams.svg: the label "international team" sits to the right of the mixed group and just under "Florida team", so it can still be read as belonging to the Florida side. The viewBox allows moving it under the mixed group (x about 270-470, y about 275). It is no longer clipped, so this is polish.
2. [Minor] time-gap.svg: the tick labels on the Finland strip ("12", "15", "18") are close together. The 08 label on the Florida strip is next to the "6" but still legible. Optional: drop "12" and "18" on the shifted strip.
3. [Minor] Task card at 390 px: "write two sentences about them (6 min)." breaks after the opening bracket, leaving "(" at the end of the line. Use a non-breaking space or an unbreakable group around "(6 min)".
4. [Minor] Figure type is about 13-14 px at 390 px (viewBox 640): readable, but tick labels are on the lower limit.

## Round 1 findings and their fate
- R1-1 (clipped "one international team"): fixed, nothing is cut off; the "one" is dropped. The proximity to "Florida team" remains, now as Minor 1.
- R1-2 (clipped "15:00 in Finland = 08:00 in Florida"): fixed, the whole line shows at both widths, centred below the strips.
- R1-3 (connector crossing tick label "12"): fixed, the dashed line runs clear of the labels.
- R1-4 (Florida strip without ticks): fixed, 0/6/8/12/18/24 are shown and 08 sits at the pink box.
- R1-5 (small labels): improved, labels are larger; remaining remark is Minor 4.
- R1-6 (plain clock times in prose): the visible prose now uses LaTeX durations (for example 15 min, 6 min). The figure labels keep the colon form; no mix seen on the captures.

## Checked
- Own captures at device scale 2 of both figures (fig 1 team-of-teams, fig 2 time-gap) at 390 and 1280 px; both read cleanly, nothing clipped or overlapping.
- Full page at 390 px with all details opened: opening, essential question, objectives, activity cards, key concepts, vocabulary, role table, Book Club tables and Challenge read at reading resolution (two crops); no horizontal overflow at 390 or 1280 (scrollWidth equals the viewport) .
- Not opened one by one: the long solution boxes further down the page, only skimmed as part of the opened full-page capture.
- Alt text and captions are present and match the figures; palette is consistent (navy Finland, pink Florida).

## Scores
illustrations 4 · typography 4 · English 4 · accessibility 4
