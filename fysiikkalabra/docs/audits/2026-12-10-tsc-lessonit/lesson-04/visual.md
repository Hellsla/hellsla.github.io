VERDICT: FAIL

# Lesson 4 visual review (390 and 1280 px)

## Findings
1. [Major] team-of-teams.svg: the label "one international team" is clipped on the right at both 390 and 1280 px (reads "one international tea"). It also sits close to "Florida team" and reads as part of the Florida side, not as the label of the mixed group below the line. Fix: widen the foreignObject or centre the label under the mixed group, and put it on its own line well clear of "Florida team".
2. [Major] time-gap.svg: the label "15:00 in Finland = 08:00 in Florida" is clipped to "15:00 in Finland = 08" at both widths. This is the figure's key message and the caption restates it, but the figure alone is wrong. Fix: widen the foreignObject to the viewBox edge, shorten it, or put it on two lines.
3. [Major] time-gap.svg: the dashed connector crosses the tick label "12" on the Finland strip. Fix: route the connector so it clears the label, or move the tick labels above the strip.
4. [Minor] time-gap.svg: the Florida strip has no tick labels, so the 08:00 box cannot be read from the figure. Add 0/6/12/18/24 or labels "$15{:}00$" and "$08{:}00$" at the boxes.
5. [Minor] Both figures: labels are 20–24 px in a 640-wide viewBox, which is about 12 px at 390 px. Tick labels are small. Enlarge them when the figure is fixed.
6. [Minor] Clock times in prose and tasks ("15:30 Finland time", "08:30") are plain text, while the figure uses LaTeX with `{:}`. Use one notation.

## Checked
- Own captures at 390 and 1280 px of both figures (fig0, fig1), and the existing full-page shots at 390 and 1280. No horizontal overflow (scrollWidth equals the viewport). Tables, strip cards and closed solution boxes look orderly in the full-page shots; I did not open them at reading resolution. Alt text is present and describes the figures, but it cannot say that the labels are cut. Figures sit after the text they explain. Palette: navy for Finland and pink for Florida, consistent. No names or logos.
- Not checked: stage-by-stage view and opened solutions at readable resolution.

## Scores
illustrations 2 · typography 4 · English 4 · accessibility 4
