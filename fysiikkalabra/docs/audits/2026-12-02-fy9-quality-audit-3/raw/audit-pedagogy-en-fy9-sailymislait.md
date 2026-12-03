VERDICT: PASS
CONTENT-HASH: d26a4f3bcc899fbb
(audit mode, round 1; unit hash `scripts/units.py hash fy9-sailymislait --lang en`; `practice.py hash units/fy9-sailymislait` = e80208732b9a22f9; the bare course form `practice.py hash fy9-sailymislait` returns the empty-input hash e3b0c44298fc1c14, which is meaningless.)

## Blocking
None.

## Findings

**Major**
1. s7 and s8 are the weakest applications (target: `tasks.json` s7, s8). s7 is read two bar values and apply E_p = mgh, W = ΔE, v = sqrt(2E/m): the worked solution (7a) says "Reading the graph: The green bar reaches 40 J". Only 7d needs reasoning. s8 a–c is a straight impulse -> p -> v -> E_k -> h chain with every step prompted ("Determine the impulse", "With what speed", "Calculate the kinetic energy ... and the height"). Against the §9 criterion of choosing the model without being led, both are guided calculations at level 2. Fix: in s7 drop the part-by-part scaffold (ask "how does the speed at the bottom change with the mass of the sled? justify" first, or ask the student to choose between energy and force methods). In s8 merge a–c into one question ("how high would the ball rise?") and keep d.
2. Workload for the unit (target: whole set). 8 tasks, 124 points, 30 parts. The lesson plan (75 min) gives 10 minutes to the long problems and sends the rest home "two or three at a time". Realistic, but there is no marking of which tasks are core; s1, s2, s6, s7 and s8 are all calculation chains with one word part each, so the set is more alike than its titles suggest. Fix: mark one of s7 or s8 as optional or replace its part a–c with an interpretation question.

**Minor**
3. Headings `### Yleisiä virheitä` and `### Hyväksytään myös` are in Finnish inside the English solutions (e.g. solutions.md under s1). The cause is the parser keys (NOTES.md §9 / docs/tyojono-loki.md); not a student-facing choice, but an English reader sees untranslated headings. Fix: display-side translation by the template.
4. Format of the common-mistake lines differs: s1–s6 "In part b, ...", s7–s8 "In part a) ...". Fix: one style.
5. s5c is a plan-writing task whose rubric (4 criteria, 6 points) is partly a checklist (light gates, air track, repeats, vary masses); a student who names three of them but gives no reason gets 2–3 points. Fix: require one stated reason per measure.
6. s4 is 15 points but only part c has a calculation criterion worth more than one point; parts a and b are explain-only. Fine for a word task, but a (calculation, 1 point) means "1.5^3 = 3.4" is worth one point of five. Fix: state in the rubric that the number alone does not earn the explanation points.

## Checked (what works)
- No heading or prompt names the model or the formula; s3b ("form a quantity whose graph is a straight line") and s5b/s5c (assess a report, plan an improvement) demand independent application. s3 uses real-looking, labelled-as-invented data with the reaction-time/deceleration linearisation (20 points, YO Part III).
- Rubrics are specific and fair; the point sums match parts (15/15/20/15/15/15/15/14). Every part has three hints; solutions follow Given-Find-Principle-Formula-Substitution-Answer-Reasonableness with a sign convention and a reasonableness check (e.g. s1c 9.4 m/s^2, s7a angle about 20 degrees).
- Common mistakes are real and tied to the parts (s1b: height 36 m used instead of path 410 m; s5b: random error claimed for a systematic shift; s6c: milliseconds not converted).
- Checked numbers I could verify: s1 (26.6 m/s; -19.7 kJ; 48.1 N; 769 N), s5 test-2 change -6.3 %, s6 d, s7 (2.04 m, -15 J, 2.5 N, 5.0 m/s) are consistent with the task data. Variety: energy with friction, collisions, data and graph, report assessment, cross-module heat (s6 with FY3), energy-conversion claims (s4).
- The unit texts (teacher.md plan, starting-point test mapped to chapters) agree with the tasks; time plan realistic.
- Not verified: the s7 and s8 graphs (not in the packet); coverage file `docs/coverage/` has no FY9 file, so coverage gaps could not be judged.

## Scores
- 2 Conceptual clarity: 4
- 3 Pedagogical effectiveness: 4
- 4 Exercise quality and variety: 4
- 5 YO examination readiness: 4 (s7 and s8 thin on independent model choice)
- 6 Experimental reasoning and data analysis: 5 (s3, s5)
- 10 Accessibility (phone use of tasks): not assessed from the packet
