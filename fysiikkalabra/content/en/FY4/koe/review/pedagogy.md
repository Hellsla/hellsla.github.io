VERDICT: PASS
CONTENT-HASH: 968b3b4deebcf585

## Blocking
None.

## Polish
- fy4-k5 d: "Compare the changes in the speeds of the wagons with each other, and the forces the wagons exerted on each other during coupling with each other" repeats "with each other" and "wagons". Suggest: "Compare the changes in speed of the two wagons, and compare the forces the wagons exerted on each other during coupling. Explain the difference with Newton's laws."
- fy4-k4 c: "interrupter of the light gate" could be "the flag (interrupter card) of the light gate", a more common term.
- fy4-k1 c and fy4-k3 use "lorry" and "truck" for different vehicles; consistent, but "lorry" (UK) next to "truck" and "pickup truck" may look mixed to a reader.
- fy4-k1 e solution: "outwards" for the normal force direction could be "away from the surface".
- Solution headings "Yleisiä virheitä" and "Hyväksytään myös" stay Finnish; this matches the FY1 translation and the page's keys, so it is only a note.

## Checked
- tasks.json against the Finnish original: every key, list length, id, point value, answer, tolerance, tag and link is identical. Every LaTeX expression and number is identical after the decimal comma becomes a point, so the translation changes no numbers, units or signs.
- All task texts, 40 answer options, rubric details and the intro were read next to the Finnish. The meaning is preserved. Distractors are still real misconceptions (velocity vs speed, v/a confusion, "force of motion", maximum static friction, ms not converted, no factor 1/2, kinetic energy conserved in a sticking collision).
- Terms: sliding friction, static friction and maximum (fully developed) static friction, normal force, free-body diagram, impulse–momentum principle, work–energy principle and Newton's laws are correct. Vectors keep the overline and magnitudes stay plain.
- Structure unchanged: Part 1 (10 items, 20 p), Part 2 choose 2 of 4, Part 3 choose 1 of 2, maximum 70 p. Part 3 is still authentic and data-driven (force plate, helmet test), with an evaluation part and an accessible first part. The task statements do not name the model.
- solutions.md follows the calc/word/graph form (Given, Find, Principle, Formula, Conversions, Substitution, Answer, Reasonableness). The diagram comes before any equation in k3. Common mistakes are real.
- figures.json: every alt text (figure description) is translated and gives the same data as the Finnish one without disclosing the answer. Figure ids and the answer-free variants are unchanged.
- practice.py check: OK. Round 2: the fy4-k5 c substitution line now reads "and" (no untranslated "ja" remains in solutions.md); the numbers are unchanged. The hash is current (17a087b5bcb5663a).
- Delta (88.4b, B 535): fy4-k6 b model answer "0.33 s" -> "0.34 s" applied with LaTeX and unit intact; it is the only line changed in en. The line from 1100 N at 0.30 s to 600 N at 0.35 s crosses 687 N at 0.341 s. No other mention, answer, rubric or figure contradicts it. practice.py check: OK. Hash 968b3b4deebcf585.
