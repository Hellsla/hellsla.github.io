VERDICT: PASS
CONTENT-HASH: b2a62e4c8445f2f5

## Blocking
(none)

## Polish
1. lesson.md "Kaava: Harmoninen voima" and the siirto task: $x$ is called "venymä tai puristuma" and is signed ($x<0$ when compressed), but the siirto task and the E_p text use "puristuma $6{,}0\,\text{cm}$" as a positive magnitude. Fix: one sentence in the E_p section: "energiassa $x$:n etumerkillä ei ole väliä, joten voi käyttää poikkeaman suuruutta". (Minor)
2. lesson.md Esimerkki, stage "Periaate": it justifies only $k = mg/x$. Why $E_\text{p} = \tfrac12 kx^2$ applies (the triangle area) first appears in "Kaava ratkaistuna" and "Järkevyys". Fix: add one sentence on the energy to the Periaate stage. (Minor)
3. inquiry.json exp-2 (and exp-1): the sim computes $F=-kx$ and $E_\text{p}=\tfrac12kx^2$ directly, so the prediction is confirmed by the formula and the result does not emerge. The hidden k and exp-3 (where k is computed from the table) soften this. Fix: let the student find $E_\text{p}$ for the 2x ratio from the graph's triangle area, e.g. by counting grid squares, before the readout. (Minor)
4. Workload: 3 predictions, 3 experiments (one optional), the interpret task, Etsi virhe, siirto, three checks and an exit ticket, besides 20 exercises, is close to more than an hour. The optional flags already help. Fix: make pred-2 and exp-1's $F_\text{k}$ column optional or merge them. (Minor)
5. Finnish: $E_\text{p}$ carries the MAFY name "harmonisen värähtelijän potentiaalienergia" under the heading "Jousen potentiaalienergia". It is correct per the MAFY rule, but a student may not connect the two. Fix: a mention in the sentence before the formula. (Minor)

## Checked
- Learning path: prerequisites suffice. The opening question gets answered: direction in Ydinajatus, the factor 4 in the E_p section, and the speed link in siirto.
- Predictions can be refuted: pred-1 includes the compressed case, pred-3 the 2x case. Option feedback repairs the misconceptions (force vs energy scaling, hand's force vs spring's force).
- The sim holds k hidden and exp-3 computes it from the data, so the k-from-slope goal is acted on, not told. interpret "mittaus" uses noisy data with a fit through the origin and has a mistake check. I verified the mistake values (0,3; 3,06) and the answer 30 N/m against the table.
- Worked example has seven stages, one step each, with a force diagram before the equation. The numbers (392,4 N/m; 0,18 J) are correct.
- The Newton III distinction (spring's force vs stretching force) is repeated in the text, the figure, Etsi virhe, check-3 and the exit ticket. The Etsi virhe distractors each carry one recognisable error.
- check-2 and siirto: the mistake values (4,743; 0,1061; 335,4; -10) are real slips with specific feedback. Solutions follow the 7-step form.
- The exit ticket tests the core ideas: slope = k, energy with the sign of x irrelevant, and the force pair.
- The explain criteria in the conclusion are observable and name the table's evidence.
- Finnish: terms match the glossary and the "N:n voimalla" case forms are right. No reading-level problem found.
- Phone and figures were not re-captured; I relied on the passing layout checks and the figure descriptions (they give the data without the answer).

## Scores
- 2 Conceptual clarity: 4. The sign convention and the force pair are clear. Only the puristuma/venymä sign wording is loose (Minor).
- 3 Pedagogical effectiveness: 4. Prediction, evidence, model, transfer all present. The load is heavy and exp-2 mostly confirms the formula (Minor).
- 4 Exercise quality and variety: 4. Lesson tasks (interpret, error-spotting, siirto, draw task) vary in kind with good mistake feedback.
- 5 YO readiness: 4. Graph reading, energy transfer to speed and sign reasoning are all in place. There is no data task with uncertainty beyond the fit-by-eye.
- 6 Experimental reasoning and data analysis: 4. Slope from fitted points, noise acknowledged, variable control locked. The sim's results do not emerge (Minor).
