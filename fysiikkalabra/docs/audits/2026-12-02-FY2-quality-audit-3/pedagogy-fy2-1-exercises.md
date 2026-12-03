# Pedagogy audit: fy2-1 exercise set (full, round 1)
CONTENT-HASH: 488edba2bc8932a7 (start and end identical)

## Critical
None found.

## Major
1. **exercises.json, fy2-1-L3-01 and fy2-1-L3-02 are not level 3** (CLAUDE.md: level 3 = reasoning, two ideas, modelling, data interpretation, unfamiliar context). L3-01: "Kuinka paljon energiaa muuttuu lämpöenergiaksi kohtien B ja C välillä?" is the lesson's single balance applied twice then subtracted; L3-02: "Kuinka paljon enemmän energiaa muuttuu lämpöenergiaksi ensimmäisessä pompussa kuin toisessa?" is two subtractions (answer 0,2 J). Both are level-2 work, and they resemble the worked example and L1-05. Only L3-03, -04 and -05 are real level 3 (three of five), meeting the minimum of three but leaving the level thin on independent reasoning. Fix: turn L3-02 into a reasoning task (predict the next bounce from the 20 % loss pattern and justify) and L3-01 into an unfamiliar-context task.

## Minor
1. **L1-05 and L2-02** restate the worked example's structure (Ep → Ek + E_lämpö, solved for a different term); acceptable as practice but not distinct. L1-01 is a one-step trivial equality.
2. **L1-04, L1-08, L2-05 (second part), L2-06 (explain), L2-07 (justify), L3-03, L3-04 b-c, L3-05 b-c**: the machine-checked answer covers only the number or a label; the written reasoning is asked but its model answer is the only criterion. Solutions give model answers, but no observable self-assessment criteria for these written parts.
3. **L3-04** uses an invented country with the note "ei oikean maan tilasto"; the exercise-bank plan asked for real Finnish data with the year named, so the course goal on comparing real magnitudes is only indirectly served. Honest labelling is correct.
4. **L2-08** and L1-03 share the figure fy2-1/kitka-pylvaat; the bank plan asked for a Sankey (energy-flow) figure at level 2, which this set does not provide (a bar-chart reading task replaces it; L3-05 is a table, not a Sankey).
5. **L2-05 and L3-05 data cells** are stored as "36.0", "5.00" (decimal point in JSON strings); I did not verify whether the page renders them with a comma.
6. **L1-10** (E = Hm) needs the MAFY lookup but E = Hm is not in the lesson text; the exercise states it, so it is taught in the task. Solution compares to dry wood 16,2 MJ/kg claimed from MAFY; not verified.

## What works (verified)
- Counts: 10 / 8 / 5 = 23 (min 5/4/3), core flags on L1-01, L1-08, L2-01, L2-06.
- Variety: numeric, concept choice with misconception-based distractors and feedback (L1-06, L1-07), true/false statements (L1-09), figure reading (L1-03, L2-08), tables (L2-05, L2-07, L3-04, L3-05), error analysis (L2-06 ikiliikkuja), reasoning chains (L1-08, L3-03). Contexts everyday (potkulauta, puhelin, lamput, keitin).
- Every task has a seven-step solution with unit conversions, rounding reason and check; L1-03/L2-08 add "Kuvaajan lukeminen". No task needs FY3 content (no W, no Q = cmΔT).
- Sig-fig reasoning in solutions consistent; L2-06 answer 20 J and L3-04 numbers (1200 PJ, 39,2 %, 218 GJ, 70 PJ) recomputed and correct.

## Checked
exercises/review/packet-pedagogy.md: exercise brief, bank plan, exercises.json, solutions.md. Did not open lesson.md, inquiry.json, the simulation or figure captures (figure kitka-pylvaat judged from solutions' reading text only).

## Scores
- 4 Exercise quality and variety: 3 - level 3 half real (two plug-in), otherwise rich and complete.
- 5 YO readiness: 3 - level 3 reasoning/data tasks are good (L3-03..05) but two of five are not independent application; written parts lack observable criteria.
- 2 Conceptual clarity (as served by the tasks): 4 - misconception-based distractors and feedback.
