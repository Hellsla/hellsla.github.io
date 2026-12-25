VERDICT: PASS
CONTENT-HASH: 6921fb433da40d98

## Blocking
None.

## Polish
- Carried from the earlier reports, outside this delta (C): k6 d) criteria 2 (timing) and 6 (wind is not steady) lie close to each other; k4 e) "Ero on todellinen vain, jos ..."; k1 j) radiation balance terms.
- k4 e) criterion 2 says one cannot be sure that the difference is real; fi says it cannot be considered real. Physically equivalent.

## Checked
- Delta over the previous PASS (hash b65fde5f50d263f7). The git diff of tasks.json, solutions.md, answers.py and figures.py against that version shows one change: the "Hyväksytään myös" section of k6 is gone. The other tasks were not recomputed or judged again here.
- The removal is right. k6 a) asks for the share of domestic production, and "Osuus lasketaan kulutuksesta" is listed under Yleisiä virheitä. The removed line accepted that same answer, so the solution contradicted itself. Its values (55 % and 7 %) also fell outside the task's answers 40.9 % and 7.8 %.
- No other correct method is lost: the removed line described another quantity, not another way to the one asked. Nothing left in k6 refers to it. The rubric of a) still matches the question and sums to 4 p.
- k6 recomputed from the table with my own script:
  - production 13 700 MW at 3 and 11 600 MW at 18; shares 40.9 % and 7.8 %
  - export 3500 MW at 3, import 500 MW at 9 and 1900 MW at 18
  - 69.6 GWh a day, 4640 houses
  - wind 23.7 TWh and nuclear 34.7 TWh a year

  All agree with the solution, the rubric and answers.py.
