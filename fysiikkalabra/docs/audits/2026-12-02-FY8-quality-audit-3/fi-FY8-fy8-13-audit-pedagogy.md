# fy8-13 pedagogy audit (full: lesson and exercise set), round 1

Content hash at start: d4daf68bdbf21366. Audit only; no gate verdict.

Captures opened: review/shots/fy8-13-sim-390.png, fy8-13-sim-1280.png, fy8-13-fig-3-390.png (painotus), fy8-13-fig-8-390.png (vaimennus graph). Not opened: the other 82 captures (figures 1, 2, 4, 5, stages, exercises). Figure judgements for those rest on the aria-labels and the source in the packet. The preview HTML was grepped to confirm decimal commas in data tables (the "1,1" cell is a comma on the built page).

## Critical
None found.

## Major

### M1. Dose quantities and the effective-dose weighting have no investigation
Class: T (new activity or restructuring).
File: content/fi/FY8/fy8-13/inquiry.json.
Evidence: the `learn` goals 1 and 2 are "laskemaan absorboituneen, ekvivalentti- ja efektiivisen annoksen…" and "selittämään, mistä suomalaisen säteilyannos tulee". The Tutki stage (`simulaatio`, `koe-1`, `koe-2`, `johtopaatos`) covers only distance and shielding. Weighting, the effective dose and the source mix are met only as text and a static figure, `ennuste-3` (revealed after reading) and the example. The conclusion `johtopaatos` asks only about distance and lead.
Why it matters: the first goal of the slot ("annos ja efektiivinen annos") is the one the student never acts on before the theory. Only `virhe`, which is optional, and the example touch it.
Fix: add a small data or model activity. For example, a table of the same absorbed dose from alpha and gamma, or a source-mix table the student sorts and sums, with a prediction about which weighting changes the ranking. Alternatively, cut `learn` goal 1 down to what the sim shows.

## Minor

### m1. The simulation computes the formula it is asked to confirm
File: inquiry.json (`simulaatio`, `ennuste-1`, `ennuste-2`).
Evidence: `calc` and `model` say "lukemat on laskettu… mallin arvoja". The photons are decoration; the readout is $40\,\mu\text{Sv/h}\cdot(1/r)^2$ and $(1/2)^{d/6}$. The experiments can refute a prediction, since the wrong options name a different value, but the sim cannot surprise. The model values are labelled honestly.
Fix: leave it. The labelling is correct, and a physical inverse-square demonstration is a different project. Optionally let the student find the half-value thickness from the data rather than being given $6\,\text{mm}$ in the prediction.

### m2. Ennuste 2 hands over the first halving
File: inquiry.json `ennuste-2`.
Evidence: "pienentää annosnopeuden arvosta 40 arvoon 20. Mitä mittari näyttää, kun lyijyä on 12 mm?" The correct option then restates the mechanism ("toinen kerros puolittaa…"). This is extrapolation from a given pattern. The tempting misconception, that two halves stop everything, is still a real distractor.
Fix: leave it. Optionally give only one data point and ask for 18 mm.

### m3. The theory-gated prediction names the stage with a stale name
File: inquiry.json `ennuste-3`.
Evidence: `"pending": "Palaute avautuu, kun olet lukenut Teoriatiivistelmän kohdan Mistä suomalaisen säteilyannos tulee."` CLAUDE.md names the stage *Teoria*.
Fix: "Teorian kohdan …".

### m4. Prediction 3 is not tested by the student's own evidence
File: inquiry.json `ennuste-3`.
Evidence: it is revealed by reading, not by an experiment. The data table is already in the lesson and the options echo the hook ("sairaaloiden tutkimuksista, avaruudesta, maasta…"). It works as a committed prediction. The page does not make the student use the STUK figure before reading it.
Fix: optional, covered by M1.

### m5. The three checks and the optional items overlap on gray vs sievert
Files: inquiry.json `virhe`, `tarkistus-1`; exercises `fy8-13-L1-06`, `fy8-13-L2-07`.
Evidence: four items ask for gray vs sievert and weighting. In `tarkistus-1` the correct option is the only one with a reason and is the most elaborate.
Fix: swap one for a different concept (for example, why the effective dose is not an individual risk).

### m6. The example's data are invented and its reasonableness check is circular
File: lesson.md, Esimerkki.
Evidence: the $2{,}0\,\text{mJ}$ yearly alpha energy is assumed, and the check says the result is "samaa suuruusluokkaa kuin… noin 4 mSv". The assumption "uniform in the whole lung" is flagged. The example is staged correctly into 8 steps and the weights are used correctly.
Fix: state that the energy was chosen to give the known order of magnitude, or drop the check line's implication that the model predicts the STUK value.

### m7. Time ($H=\dot H t$) is in the sim but never investigated
File: inquiry.json.
Evidence: `t` is locked in both experiments. Time first matters in `siirto` and in exercises, where it is solid. The sim's time slider and "Käynnistä aika" are visible controls with no task.
Fix: a third short optional experiment, or mention in the lead that time is used in the later task.

### m8. The decorative photo does not teach
File: lesson.md, `dosimeter-japan.webp`.
Evidence: the caption says the display tells passers-by the dose rate, but the photo sits between the radon text and the radon "pysähdy" and is about neither. The Radiacode photo ("4,45 pulssia sekunnissa") is tied to the background text and is fine.
Fix: move it under the background-radiation paragraph or drop it.

### m9. Level placement of a few exercises
Files: exercises.json `L2-09`, `L3-02`.
Evidence: `L2-09` has four parts, including finding the figures in two STUK reports, which is level-3 work. Its part d) already says "pelkkään annosnopeuteen perustuva arvio jää niin paljon pienemmäksi", which gives away the conclusion. `L3-02` is proportional scaling plus an addition, which is level 2. Level 3 is otherwise sound (`L3-04`, `L3-05` and `L3-06` use data, assumptions and a critique of the model).
Fix: reword d) to "Vertaa… ja selitä eron syy"; consider moving `L3-02` to level 2 or adding a second step.

### m10. Misconception box not used in any activity
File: lesson.md, "Yleinen virhekäsitys" ("luonnon säteily on vaaratonta").
Evidence: no task, option or check uses the natural-versus-artificial misconception. Only the box and the tilted ennuste-3 feedback address it.
Fix: one distractor in `tarkistus-1` or a hook option would do.

## Checked and sound
- Prerequisites: `kertaus` is optional and tied to the phenomenon; the `prior` items fit.
- Feedback in the predictions repairs the misconception and uses model values only after the reveal.
- Experiments: initial values set, controlled variables locked, `min` 3 before reveal.
- The conclusion explain has observable criteria and calls the numbers "mallin arvoja".
- `tarkistus-2` figure: the graph (checked at 390 px) is readable, the axis at 10 µSv/h with a grid, and the answer is not printed. Hints do give $80$ and $40$ only at hint 3.
- Spot-checked answers: L1-07 0,20; L2-06 11,2; L3-01 5,0; L3-03 0,74; L3-04 59; L3-05 2,4; and `siirto` 12,5 µSv. All agree with the solutions.
- Exercise set: 24 items (8/10/6), several kinds (concept choice, data, error analysis, graph, experiment), complete solutions with a reasonableness check.
- Phone: the sim at 390 px shows the picture, controls and key values, with text in the closed boxes. The painotus figure is legible, uses colour for alpha but also the label $20\,\text{mSv}$, and is a scheme not to scale as stated.
- Finnish: no spelling slips found in the packet text; decimal commas hold in built tables.

## Scores
Dimension labels are my reading: 2 learning path and goals, 3 activities and inquiry, 4 lesson form and figures, 5 exercises and exit ticket, 6 Finnish and phone usability.
- 2: 4
- 3: 3
- 4: 4
- 5: 4
- 6: 5
