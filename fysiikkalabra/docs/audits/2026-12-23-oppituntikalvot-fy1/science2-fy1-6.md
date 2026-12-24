VERDICT: FAIL

# Science review 2: slide deck fy1-6 (all 15 slides, new figures)

Every number and every sentence of the slides is right. Two of the new figures give a wrong or ambiguous picture (figure code: `lessons/FY1/fy1-6/kalvot_figures.py`).

## Must fix

1. **Slides 4 `pysahdy-nopeus` and 5 `kiihtyvyys`, figure `speeds`: the velocity of a falling ball points sideways.** The slides are about a falling body, but the three blue velocity arrows are horizontal. The chapter's figure draws them downwards, and slide 8 defines $v$ as "nopeus alaspäin". The lengths are right (110 : 220 : 330 = 1 : 2 : 3).
   - Fix: three balls side by side at the same height, each with its arrow **straight down** below it, lengths 1 : 2 : 3 (e.g. 90, 180 and 270 px). Above the balls "1 s", "2 s", "3 s"; at the arrows "9,81 m/s", "19,6 m/s", "29,4 m/s".
   - Label text: "Putoavan pallon nopeusnuoli osoittaa alas ja pitenee joka sekunti yhtä paljon: 9,81, 19,6 ja 29,4 m/s."

2. **Slide 7 `pysahdy-hoyhen`, figure `drag`: the orange arrows are not named.** Only "sininen: ilmanvastus" is written; that orange is the weight is said only in the hidden label text. In this deck a downward orange arrow is the direction of motion (slides 2, 12, 13) and blue is velocity (slides 3–5), so the figure can be read as "the hammer has the larger velocity".
   - Fix: name both, e.g. two lines at the top: "ylös: ilmanvastus" and "alas: paino", each in its arrow's colour. Better still, draw both forces in the house force red and write the name at each arrow: "ilmanvastus", "paino".

## Polish

3. **Slide 7, `drag`: proportions.** The hammer's air resistance is a third of its weight (40 : 120 px), far too much for a hammer dropped at home, and its weight is only twice the feather's. The feather's 50 : 60 is fine. Shorten the hammer's blue arrow to the smallest that can be drawn (about 24 px with a small head) and add "Nuolet eivät ole mittakaavassa."
4. **Slides 12 `esim1` and 13 `ratk1`, `bridge`:** "$v_0 = 0$" uses a symbol the chapter does not introduce, and it nearly touches the stone. Write "levosta" and move it about 10 px right.
5. **Slide 2 `herate`, `moon-drop`:** the feather's lower end is 12 px below the hammer's (252 and 240), so as drawn the feather would land slightly first. Put the lower ends at the same height.
6. **Slides 6 `massa` and 15 `virhekasitys`, `same-fall`:** the "5 kg" label touches the ball, and the dashed lines start right at the "s" of "0 s", "1 s", "2 s". Raise the labels about 10 px and start the lines at x = 80.
7. **Slide 15 `virhekasitys`:** "Nopeus itse on $g\,t$" holds only from rest, as slide 11 shows. Proposed: "Levosta lähteneen kappaleen nopeus on $g\,t$."
8. **Slide 11 `pysahdy-ei-levosta`, `vt5`:** the figure is visible from the start, and its point beside the 25 gridline gives the answer away. If that is not wanted, reveal the figure with the answer.

## Checked and right

- Recomputed: 9,81; 19,62; 29,43; 39,24 m/s; drops 4,905; 19,62; 44,145 m; 5,0 + 19,62 = 24,62 ≈ 25 m/s; 14,715 m/s = 52,974 km/h, so 15 m/s and 53 km/h; 19,6/2,0 = 9,8 m/s².
- `title`: hammer and feather level; the gaps between the three images grow 3 : 5, as after 1, 2 and 3 equal intervals.
- `free-fall`: to scale (9,4 px/m), all labels right.
- `same-fall`: drops 1 : 4; radii 20 : 34, so the volume ratio is 4,9, right for 1 kg and 5 kg of the same steel.
- `vt`: points, line, axes and the triangle from 1 s to 3 s. `vt5`: starts at 5, passes 24,6 at 2 s, slope 9,8.
- `bridge`: arrow down, 1,5 s as in the task. `moon-drop`: equal arrows.
- Slide 14: the photo matches its text. Slide 10: opening view only; the simulation was not run.
- No cut-off labels; the near-touching ones are in items 4 and 6.

## Delta re-check

**PASS** (commit d0893786, new renders of slides 2, 4–7, 11–13 and 15). This replaces the FAIL above.

- Item 1 fixed: in `speeds` the arrows point down, lengths 90 : 180 : 270 = 1 : 2 : 3, values and label text right.
- Item 2 fixed: in `drag` every arrow is named, "ilmanvastus" or "paino".
- Item 3 fixed: the hammer's air resistance is short (24 px against 120 px), and "nuolet eivät mittakaavassa" is on the figure.
- Items 4–7 fixed: "levosta" beside the stone; the hammer's and feather's lower ends level; labels and dashed lines clear of each other; "Levosta lähteneen kappaleen nopeus on $g\,t$."
- Item 8 fixed: `vt5` no longer has `"f": false`, so it is a reveal step and is not shown with the question (checked in kalvot.json; the renders show the slide fully revealed).
- The changes broke nothing: no new overlaps, cut-off labels or contradictions with the text.
