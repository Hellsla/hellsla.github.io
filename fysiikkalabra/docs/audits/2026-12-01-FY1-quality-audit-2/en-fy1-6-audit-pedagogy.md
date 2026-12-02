VERDICT: FAIL
CONTENT-HASH: c0491df37fb81267

## Blocking
- **Major** — `inquiry.json` activities `exp-3`, `johtopaatos`, `check-3` and `lesson.md` ("Mass does not affect falling") — The experiment varies only mass, with both balls the same size. The table therefore shows that in air mass does change the speed: the heavy ball reaches 37.5 m/s and the light one 10.5 m/s. The conclusion model answer and the theory then say "the difference comes from the air, not from mass as such". Theory and check-3 also attribute the effect to "wide, light" objects, but size is never varied and the sim has no size control. A student can reasonably decide that the page contradicts its own data. The distractor feedback "air slows a light ball more" never says why. Fix: say that air resistance matters more the less the mass is for a given size and speed. Either add a size or shape parameter to exp-3, or drop the "wide" claim. Reword the conclusion to "mass matters only because air resistance is also acting".

## Polish
- **Minor** — `lesson.md` Key idea, `free-fall` figure — It prints fall distances 4.9, 19.6 and 44.1 m. These come from $s = \tfrac12 g t^2$, which the lesson never derives. Fix: show only the speed arrows, or note that the distance formula comes later.
- **Minor** — `lesson.md` Formula section — "velocity" and "speed" are mixed (Δv "change in velocity"; the figure's "velocity arrow"). FY1 has no vectors. Fix: use "speed" throughout.
- **Minor** — `exp-1`/`exp-2` — The sim only evaluates $v = gt$, as the model answer admits. The one dataset with scatter (`data`, simulated) is optional. Fix: make `data` a core step, or label the sim values as the model's before the table.
- **Minor** — `pr-matka` correct feedback — Display math is followed by a stray full stop ("$$…$$. In uniform motion…"). The worked example's stage 4 ends with the awkward "This is substituted in place of the unit". Fix: rewrite both sentences.
- **Minor** — `fy1-6-sim-390.png` — At 390 px the canvas axis labels are about 9 px. Fix: enlarge the labels or point to the fullscreen button.

## Checked
- The hook matches the slot goals and the retrieval item (average speed, 1.1 m/s) leads into a changing speed.
- Prediction 1 and prediction 2 each have distractors from a real misconception, feedback that repairs it, and a reveal gated on 3 table rows.
- Locking and varying are correct in all three experiments (t; mB; mB).
- The worked example has 7 stages with one idea each, and its numbers check (14.7 m/s, 53 km/h).
- The `virhe` item (g read as a speed), the `siirto` transfer (3.7 m/s², 11.1 m/s), the hints and the mistake values are real and correct.
- The three checks cover concept, representation and calculation (108 km/h gives 3.06 s), and an explain item with observable criteria.
- The exit ticket tests $v = gt$ and a ratio, and does not repeat the example.
- The workload is one lesson (2 predictions, 3 short experiments, 1 optional data task).
- The figures are legible and sit by their paragraphs. The hero figure matches the question.
- The captures show no clipped content at 390 px.

## Scores
- 2 Pedagogy and learning path: 4. A clear path, but the air/mass story contradicts itself (Major).
- 3 Lesson form: 4. The staging and figures are good (Minor items).
- 4 Tasks and feedback: 4. The feedback is repairing; exp-3 and the conclusion send mixed messages.
- 5 Language (English): 4. Clear; Minor phrasing only.
- 6 Phone usability: 4. Fine; the canvas labels are small.
