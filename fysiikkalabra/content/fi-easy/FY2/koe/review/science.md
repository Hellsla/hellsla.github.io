VERDICT: PASS
CONTENT-HASH: 4ad0e85a0311767e

## Blocking
None.

## Polish
- Carried from the earlier reports, outside this delta (C): k6 d) criteria 2 (timing) and 6 (wind is not steady) lie close to each other; k4 e) "Ero on todellinen vain, jos ..."; k1 j) radiation balance terms.
- k4 e) criterion 2 is worded differently from fi ("cannot be sure"); physically equivalent.

## Checked
- Delta over the previous PASS (hash 6921fb433da40d98, commit 167bc2bec). The git diff of tasks.json, solutions.md and answers.py shows one change: in k3 the heating value of light fuel oil is 40.6 MJ/kg instead of 42.7 MJ/kg, with the numbers of part b that follow from it. Other tasks were not judged again.
- k3 recomputed from the task text with my own formulas (useful heat 64 800 MJ):
  - a) 4484 kg, unchanged (pellets only)
  - b) 64 800 / (0.90 · 40.6) = 1773 kg, about 1800 kg; the rounded answer is within the 2 % tolerance, the old 1686 kg is not
  - ratio of the heating values 2.39, of the masses 2.53, of the efficiencies 1.06; 2.39 · 1.06 = 2.53, so "2.4", "2.5" and "about 6 %" agree
  - c) 8538 kg and 5328 kg, rightly unchanged: the emission is the factor (g/MJ) times the fuel energy (76 235 MJ and 72 000 MJ), and the heating value is not needed
  - d) rests only on c) and has no number from the heating value
- Task, answer, rubric, solution and answers.py agree; b) is still 3 p.
- No old value is left in k3 (42.7 MJ/kg, 1686, 1690, 1700 kg, 2.5 for the heating values, 2.7 for the masses). The 42.7 in k2 is the grid energy in kWh, 38.4 / 0.90, and is right.
