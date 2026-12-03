VERDICT: FAIL
CONTENT-HASH: 55cb1064d827b4e7

AUDIT (report only), pedagogy, English version of fy9-koe (unit, 24-question review test, 4 Sovella tasks), main 9267d3b5. Counts: Critical 0, Major 4 (all inherited from the fi audit, all still present in the English text on current main), Minor 14 (12 inherited, 2 English-specific). The FAIL rests only on the inherited Majors. The English translates the Finnish faithfully: I compared activity ids, option and correct-option positions, answers and part points with `content/fi`, and none differ. Another worker is fixing the Majors; I judged main as it stands.

## Blocking
1. Major (inherited from fi audit, Major 1), `inquiry.json` activity `hook`. The hook gives its answer before the student acts. Quote: "Eetu writes what is known, which law applies and why, solves the formula, substitutes the values with their units and compares the result with the rider's weight. The examiner gives Eetu clearly more points." The question follows: "What must a physics answer contain besides the right number, and why?" Fix: describe the answers without the list ("Aino writes two lines, Eetu a page"), ask "Why do the points differ?", and leave the content of a good answer to the Tutki scoring task.
2. Major (inherited, Major 2), `hook` against Tutki `vastaukset`. Quote: hook "Both end up with the number $71$"; Tutki answer B: "$F \approx 7.1\,\text{N}$" (a decimal-point error), A "$71.04$". The model answer ("B gets more points, although A's number is more nearly right") contradicts the hook, which also says Eetu compares the result with the rider's weight, a step B lacks. Fix: make the hook the scooter situation of the Tutki task, with the two answers the student scores afterwards.
3. Major (inherited, Major 3), `unit.md` "Graphs and formulas on the computer", formula $k = \Delta y/\Delta x$ and figure `graph`. The text says "$\Delta y$ and $\Delta x$ are the differences of the vertical and horizontal coordinates". The figure source (line 240–242) has "$\Delta x = 2.48\,\text{m}$" on the vertical leg, "$\Delta t = 4.0\,\text{s}$" and "$k = \Delta x/\Delta t \approx 0.62$". A student reading the text sees Δx as horizontal and the figure shows it vertical. Fix: say in the text that for a $(t, x)$ graph the slope is $\Delta x/\Delta t$, "vertical over horizontal", or draw the figure with generic y and x axes.
4. Major (inherited, Major 4), s2 against `fy9-aallot-s3`. The pendulum task is the same in both units (the same lengths 0.200–0.950 m, T² against L, the slope, the offset of about 1.5 cm). `teacher.md` "Differentiation" also names it. Fix: replace one with a task of another kind (a spring, or a log-log graph).

## Polish
Inherited from fi audit (Minor):
- The four tasks are worth 15, 16, 14 and 16 points; the unit teaches 15 and 20.
- The worked example's step headings ("Given and find", "Rearranged formula", "Unit conversions", "Result") differ from the model solutions'. The page explains the mapping.
- The Ennusta items are retrieval checks; the correct option is the longest in pred-1, pred-2 and pred-4.
- `check-2` asks for "the right precision", which a 2 % tolerance cannot check (0.4444 and 0.44 both pass).
- s1 a (3 p) and b (2 p) are one-step plug-in parts.
- `teacher.md` "about 3–4 min each" for a full seven-step solution is too short.
- s1 e: the solution mentions "braking on the way down", which is not in the task.
- The 12-minute slot for theory, example and formula editor is tight.
- s3 c treats "6 h" as two significant figures, although the task sets the time span.
- s4 c: repeats do not reduce the energy meter's 0.001 kWh resolution (a larger reading does).
- `testi-16` "desk lamp" is normally a mains lamp; use a battery lamp.
- The s2 b rubric and the "Accepted also" list give no credit for a (√L, T) graph.

English-specific (Minor):
- `teacher.md` "Using the review test". Quote: "The chapters of FY7 are not on the site yet, so the feedback of the FY7 questions names only the module." The Finnish `teacher.md` has no such bullet, and the English review-test feedback links `fy7-10`, `fy7-5` and `fy7-4`, which exist. Fix: delete the bullet (translation drift).
- s3: "Six hours later, at $13.00$" reads as a decimal number in English. Fix: "at 1 p.m." or "13:00".

## Scores (EDITORIAL_QUALITY_STANDARD)
- 2 Conceptual clarity: 4.
- 3 Pedagogical effectiveness: 3 (the hook discloses and contradicts; the Tutki evidence works once the hook is fixed).
- 4 Exercise quality and variety: 4 (the duplicate is one weak task; the solutions are complete).
- 5 YO readiness: 4.
- 6 Experimental reasoning: 5.

## Checked
The English idiom is natural and the terms are consistent (command words, "marking scheme", "reasonableness"). I recomputed s1 a–e (36.2 kJ, 134 W, 214 W, 262.7 kJ, 12 %), s3 c (1.455 W), s4 b (86.2 %) and the review-test answers and mistake values (density 2700, power 0.60, fireplace 26.25, 458.8, 277.4, braking 7.8125, 8.93, 0.7795, 72.0, 28.9, 0.30, 656.5 nm and their wrong values). All agree. Distractors are misconception-based; the feedback names the error. Figures were omitted from the packet; I read the slope figure from its source in `unit.md` only. Not run: the browser, and the 360 px captures.
