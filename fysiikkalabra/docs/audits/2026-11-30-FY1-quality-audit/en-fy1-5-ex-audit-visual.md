AUDIT (visual, full) fy1-5 exercises en. CONTENT-HASH: 2ccd524b645fe8c9 (captures from the lesson shots folder, open-exercises-*)

## Findings
No Critical, no Major.
- [Minor] fy1-5-L2-08, option graphs (capture open-exercises-L2-1280-7): the four option graphs are scaled into half-width cards, tick and axis labels fall to about 7 px ("s (m)", "v (m/s)"); the choice rests on reading them, and at 390 px they shrink further. Fix: let each option card show its graph at full card width (two cards per row only above about 700 px), or enlarge the tick labels in `pick_st`.
- [Minor] same task, same capture: the feedback of the chosen wrong option opens inside its card, which stretches the neighbouring card of the 2×2 grid into a tall, empty right column ("large empty column beside an opened card"). Fix: show feedback below the whole option grid.
- [Minor] fy1-5-L2-08 Graph B feedback: "Even as a velocity graph B would not be right: the position decreases on the way back, so the velocity … is negative." Awkward and the paragraph piles three ideas. Fix: "Nor would B be right as a velocity graph: on the way back the position decreases, so the velocity $v = \Delta s : \Delta t = -1.0\,\text{m/s}$ is negative." Split the "In it, standing still is …" sentences into a separate paragraph.
- [Minor] fy1-5-L1-09 hint: "*Äänen nopeuksia eri väliaineissa* (speeds of sound in different media)" — the Finnish table title is correct for the MAFY table but may confuse a non-Finnish reader. Fix: "(in the MAFY table, the Finnish title *Äänen nopeuksia eri väliaineissa* = speeds of sound in different media)".
- [Minor] fy1-5-L2-07 solution, FORMULA block (capture contact-5 #56): the rows $\varepsilon = \Delta t : t$, $\Delta t/t \le 0.020$, $t \ge \Delta t/0.020$, $s = vt$ are set staggered, not aligned at the relation sign. Fix: one `aligned` block with `&=`, `&\le`, `&\ge` anchors.

## Checked
contact-5; open-exercises-L2-1280-7 (L2-08 options, feedback, model answer), L3-1280-2 (L3-01 end, L3-02 solution); L2-04 lightning figure and L1-09 and L2-xx solutions via contact-5 (solutions follow given/find/principle/formula/conversions/substitution/answer/reasonableness, KaTeX clean). English page figure descriptions are English (checked in the built page). Level 1 and 3 captures otherwise not opened one by one.

## Scores
- illustrations 4: lightning and graphs good; option graphs small.
- typography 4: consistent chains, units upright, `\cdot` and colon used; no clipping seen.
- English 4: clear task wording, a few stiff feedback sentences.
- accessibility 4: figures have descriptions; option card layout and tiny tick text the only issues.
