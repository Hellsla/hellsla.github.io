VERDICT: PASS

# Visual and editorial review: Transatlantic Space Camp corrections

## Critical

None.

## Major

1. **C2 search-route figure, left grid (`kuvat/c2-grid-routes.svg`; project-c2 captures).** The new way round the obstacle goes up into row 2 and runs back along the line already drawn there. At 360 px and in the before/after sheet this shows as one straight row with two branches hanging from it (two T-junctions), so the route reads as a fork and its order cannot be followed. The right grid is clear.
   Fix: draw the repeated stretch beside the first one, not on top of it: replace `H105V105H165V135` with `H105V114H165V135` in the first path.

2. **A2 greenhouse figure (`kuvat/a2-greenhouse-build.svg`; project-a2 captures).** The new dotted wire comes up along x = 130, which is the greenhouse wall. Above the ground line the dots lie on the solid wall and disappear, so the wire seems to end at the bottom corner of the box and not at the fan. The connection the correction was meant to show is not visible.
   Fix: bring the wire up outside the wall and into the left side of the fan, for example `M422 198V282H96V214H108`.

3. **Raw LaTeX in table labels on a phone (project pages a1, a2, a3, b1, b3, c3, d2). Not caused by this change, but serious.** At 360 px the table rows show labels such as `Voltage $U$ ($\text{V}$)`, `Max ($^\circ\text{C}$)` and `Change $\Delta p$ ($\text{hPa}$)`; in A2 also `Readings $N$`. At 1280 px the headings render correctly. The phone layout prints the `data-label` attribute through CSS (`.kr-table td::before`), where KaTeX does not run, which is probably why the automatic check did not find it. The two new "0 (end)" rows of the A3 table carry the same labels.
   Fix (shared code, so its own change): in the table renderer or template, show the phone label as a real element that KaTeX processes (or copy the rendered heading into the cell), and add a check for `$` in `data-label`.

## Minor

1. **A3 figure (`kuvat/a3-panel-angle.svg`).** The new return wire crosses the stand post with no hop and can look joined to it. Fix: `M440 246V262H248Q240 252 232 262H180V252`.
2. **Book Club, milestones III and IV.** The new sentence "The others listen to a mixed group ..." stands between "the mixed group has about 8 minutes" and "The mixed group compares ...", which breaks the thread. Move it after the "compares" sentence.
3. **D3, search-method step.** One sentence has two colons, a semicolon and a long bracket, and "1 to 4 is the user" is unclear. Suggested: "For the search method, write the steps. Make a random allocation: give out the supply one unit at a time and roll a die for each unit (with four users, 1 to 4 picks the user; on 5 or 6 roll again). Score the allocation by the measure you chose first. Keep the best of your tries (...)."
4. **A2, "What you need".** The long bracket about the fan driver holds a safety warning and separates "a fan and a driver" from "or an LED". Put the explanation and "Never connect a fan straight to a board pin ..." in sentences of their own, after the LED alternative.

## Checked

- Before/after sheets of all eight changed figures (both files).
- A2, A3, B1 and C2 (grid) SVGs rendered at phone width (328 px wide, 3x) for line attachment. B1 is correct; the two zigzag pieces in B2 read as a data gap and match the caption.
- Page captures: project a2, a3, b1, b2, c2 at 360 px (A3 also one slice at 1280 px); lessons 2, 5, 6, 8, 10 and 15 at 360 px (overview, not every slice).
- Lesson 5 box "Show the counts for build C": opens correctly, wraps cleanly, and its counts agree with the table as read.
- A3 table: the two "0 (end)" rows are present and consistent with B1 at both widths (apart from Major 3).
- Long new sentences and formulas in the captures viewed wrap without clipping at 360 px. New wording read in the diff.

## Not checked

- Page captures of lessons 12, 13, 16 and the Book Club page were not opened; their changes were judged from the diff.
- Other widths than 360 and 1280 px, print, dark theme, screen-reader output, and the space-timeline simulation on the page (its changed alt text was read in the diff only).
- The wording edits made after the captures were judged from the diff only.
- Physics and facts are outside this review.

## Round 2

Verdict: PASS. No Critical or Major finding remains in what this change contains.

### Earlier findings

- Major 1 (C2 route): fixed. The way round the obstacle now runs beside row 2 with a visible gap at phone width, and the route can be followed as one line.
- Major 2 (A2 wire): fixed. The wire comes up outside the wall and ends at the left side of the fan.
- Major 3 (raw LaTeX in phone table labels): still there, as a known issue outside this change. It is in shared code that this branch does not touch and is to be handled as a separate shared change. It does not count towards this verdict.
- Minor 2 (order of sentences in Book Club): resolved by the wording fix listed in KATSELMOINTIKORJAUKSET.md (judged from that list; the capture predates it).
- Minor 1 (A3 wire crossing the stand), Minor 3 (D3 sentence) and Minor 4 (A2 long bracket, now somewhat shorter in wording) remain. They do not block.

### New, Minor

1. **Lesson 10, budget task (new wording).** In "If they already have all the spare power, say why no such plan exists", "they" can be read as referring to "which system". Suggested: "If the cabin heater and the radio already have all the spare power, say why no such plan exists."

### Checked in round 2

- arkki-katselmointi.png; the A2 and C2 (grid) SVGs rendered again at 328 px wide (3x).
- Lessons 12, 13 and 16 and the Book Club page at 360 px (overview of the slices with changed content): no clipping, overlap or broken formula seen.
- The wording fixes listed in KATSELMOINTIKORJAUKSET.md were read in that file, not on rebuilt pages, so their wrapping was not checked.
