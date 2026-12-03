# Pedagogy audit: fy2-7 exercise set (full)
CONTENT-HASH: a087415b76d715f9
Audit only; no gate verdict. Nothing found is Critical. The set has 24 tasks (9 / 10 / 5), above the minimums of 5 / 4 / 3. I did not open lesson.md or inquiry.json.

## Critical
None.

## Major
1. **L2-10 (`exercises.json`)** is a four-part Fingrid task at level 2, with only b) checked (11,6 GWh). Parts c) ("miksi tuotannon ei tarvitse vastata kulutusta") and d) (the annual production mix) need grid balancing and imports, which the exercise brief (Kaava, Esimerkki, Tiivistelmä) does not teach. The solution for c) and d) uses Fingrid values from other hours (klo 1:00: 7639 MW, 12 791 MW; klo 10:00: 5885 MW) that the task table does not show, so the student cannot reproduce the model answer. It is also off the chapter's goal (transmission loss), and its level is nearer 3. Fix: cut it to a) and b), keep the hourly values in the table, or move it.

## Minor
- **L1-01 is the worked example's model with other numbers** (E · η, 500 MWh, 4 %; the example has 245 MWh, 9 %). CLAUDE.md says no task repeats the worked example. L1-04 is the same task with power in place of energy. Level 1 has 9 tasks, most on one pattern (L1-01, 03, 04, 07 and 08 differ only in which quantity is asked for). Fix: replace L1-04 with another kind of task, such as reading a quantity off a graph.
- **Level 3 is thin on reasoning.** L3-01, 02 and 03 are multi-step arithmetic; only L3-04 and L3-05 are data tasks with a written argument (L3-04c and L3-05c are written parts with no checkable criteria, only a model answer in the solution).
- **L1-06**: the correct option is the longest and word for word the model answer, and distractor 1 ("lisää tuotettua energiaa") is implausible. L2-07's correct option is also the one that adds the contrast.
- **Wording "sisäenergiaksi"**: the feedback in L1-06 and L2-07 and the solutions use it, although the course scope has no internal energy and the lesson does not define it (see the lesson audit).
- **L2-06**: the answer is 0,0625 MW, but the solution rounds to "0,063". Both fall within the 2 % tolerance. The task text says "Päättele taulukosta" without naming the pattern, which is fine and a good level-2 demand.
- **L3-03**: the unit "kpl" is a count; the task is fine but the answer is 65,7, shown rounded to 66.

## Strengths (verified from the packet)
- A real mix of kinds: concept choice with misconception-based feedback (L1-06, L2-07), a two-step choice with a reason (L2-08), two figure tasks (L1-02, L2-09; the figure is needed), a MAFY lookup (L1-09), a monthly data table with interpretation (L2-05), and data models (L2-06, L3-04, L3-05).
- The arithmetic checked by hand: L2-05 (9,62 %, monthly 9,1 / 8,9 / 9,8 / 11 %), L3-01 (21,0 MWh), L3-02 (13,0 MWh), L3-03 (65,7), L3-05 (4,14 %, p/P constant, consistent with the I²R hint). Solutions follow the seven steps, have a check, and the diagram-first rule does not apply.
- L3-04 (house improvement plus network loss) joins the lesson to the sustainable-energy goal.

## Checked
Packet (exercise-bank plan, brief, exercises.json, solutions.md). I recomputed the answers above; I did not open captures. The hash was the same at the start and end.

## Scores
- 2 Conceptual clarity: 4. The percentage-of-the-wrong-base and "energy disappears" mistakes are targeted.
- 3 Pedagogical effectiveness: 4. Progression is clear; one task goes beyond the brief.
- 4 Exercise quality and variety: 4. Wide variety, but level 1 repeats one pattern and L2-10 is overloaded.
- 5 YO readiness: 4. Data, reasoning and unit conversion appear; level 3 has few argument tasks.
- 6 Data analysis: 4. Sources and "example data" are labelled; L2-10 solutions use values the student is not given.
- 10 Accessibility (phone use of tasks): not tested here (packet only); no finding.
