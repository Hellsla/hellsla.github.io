VERDICT: PASS
CONTENT-HASH: e75f3a29fab9044e

## Blocking

## Polish
- lesson.md:333 — the summary still says "the surface of an insulator" while the theory (line 156) now says "a surface other than metal" — use the theory's wording in the summary too.
- assets/sims/fy7/fy7-15/sim.js:19 — with two polarisers the readout "angle between the transmission axes" is |θ3 − θ1|, so θ3 = 180° reads 180° although the axes coincide (cos² = 1.000 is right) — show min(d, 180° − d). Not changed since the last round.

## Checked
- Delta review: the packet's diff, and the approved text changes in inquiry.json, meta.json and lesson.md read from git; the rest stands as passed earlier.
- lesson.md:156: the new wording is right (non-metals reflect the component parallel to the surface more strongly; metals excepted) and removes the earlier "insulator" polish item.
- `star()` in sim.js: the arrow length is now multiplied by √((SQ sin a)² + cos² a), the same foreshortening as the discs (1.00, 0.75, 0.34, 0.75). Only the drawing changes; the state and intensities do not.
- The unpolarised-light arrows of the theory figure are foreshortened the same way; the head-on views keep equal arrows, so equal directions are still shown.
- Recomputed by script: 50/46.7/37.5/25/12.5/3.3/0 % for experiment 1; 0/9.4/12.5/9.4/0 % for three films; the linear option's 33.3 % at 30°; Brewster 53.1° and 56.3°; `siirto` 2.128 m.
- Conclusion's model answer: drops of 12.5, 25 and 12.5 percentage points over the three 30° steps are right.
- New experiment `koe-kalvo`: only θ1 varies, the measured key i1 is in simState and is 50 % at every θ1; it tests prediction 2, and experiment 1 tests prediction 1.
- Reordered predictions: one correct option each, feedback reasons and numbers right.
- New third check (is the lens polarised?): two-lens test, unchanged brightness for a merely dark lens and 12.5 % at 60° are right and answerable from the table of experiment 1, without Malus's law.
- Goal and `contribution` now tie reflected light to sunglasses only (earlier polish item fixed).
