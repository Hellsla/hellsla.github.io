VERDICT: PASS
CONTENT-HASH: 5564a6e61f2b3182

## Blocking

## Polish
- lesson.md:169 — the check question names only "paksumpi"; the wave is slower because the string is heavier per metre, as the paragraph above says ("paksussa ja raskaassa"). — write "toinen on paksumpi ja raskaampi", also in the answer.
- inquiry.json:123 — `a` = 1,0 mm is the end's displacement only for the string; in the pipes the open end's displacement is a·cot kL or a·tan kL, so `a` is a measure of the loudspeaker's drive. — add a few words, e.g. "putkessa a kuvaa kaiuttimen herätteen voimakkuutta".
- lessons/FY5/fy5-13/lesson-answers.py:38 — the comment "about 1–3 mm between" is wrong near a peak: 95 and 105 Hz give 6,0 mm (the values are right, no student text uses it). — correct the comment.

## Checked
- All numbers of the text, inquiry, hints, mistakes and exit ticket recomputed with own formulas; they agree with lesson-answers.py (143 m/s, 0,433 m, 170 Hz, 113, 227, 0,80 m, 0,40, 2,4 m).
- Simulation model recomputed independently as a sum of 400 successive reflections with damping: the same A, nodes and antinodes as the closed form.
- Simulation run in the browser: string 100/200/300 Hz 16,7 mm with 2/3/4 nodes, 150 Hz 1,0 mm; closed pipe peaks 100/300/500 Hz, 200/400 Hz 1,0 mm, 150 Hz 1,4 mm; open pipe peaks 200/400/600 Hz; 36 nodes counted right at 700 Hz, L = 1,50 m, v = 60 m/s.
- Experiments 1–3: length and wave speed constant, only f varies; the peaks fall on the 5 Hz slider steps; feedback numbers match.
- Conditions stated: ideal reflection, displacement (not pressure) nodes, end correction neglected, damping, slowed and enlarged motion, model values.
- Boundary conditions, f_n = n·v/(2L) and n·v/(4L) with odd n: the same in theory, summary, feedback, solutions and exit ticket.
- Superposition animation at 0, 250 and 500 ms: sum equals incoming plus reflected, wall and marked points stay nodes, phase step T/8 right.
- Figures of nodes, string, pipes and hero, and the four option figures of check 1: node and antinode positions and L–λ relations right.
- Choices: exactly one correct each; every distractor wrong and its feedback right.
- Scope within FY5; worked example symbolic first, rounding and reasonableness check sound.
