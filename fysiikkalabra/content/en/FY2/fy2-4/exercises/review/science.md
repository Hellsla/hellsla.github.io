VERDICT: PASS
CONTENT-HASH: 82eecf4a59175fb2

## Blocking

## Polish
- solutions.md L3-03 Vastaus — the rounding reason still names 240 J (three significant figures by the house rule); the limiting data are η = 90 % and the square readings (2 and 8); name those (carried from the previous report, outside this diff).

## Checked
- Hash 82eecf4a59175fb2 at the start and the end; delta judged against the current L3-01 task, table, solution and answers.py.
- Recomputed in one script: halving gives 150, 40, 10 (A) and 20, 100 kJ (B), greatest 150 kJ = answer (unit kJ, tolerance 2 %, unchanged in answers.py and exercises.json); η_A 50 % → 68,75 % ≈ 69 %, η_B 40 % → 65 %; rises 18,75 ≈ 19 and 25 percentage points, as the new Vastaus says; A after the change 550 + 150 + 80 + 20 = 800 kJ.
- The added condition {'fi': '"Kummankin pumpun arvot koskevat samaa käyntiaikaa"', 'en': '"The values of both pumps cover the same running time"', 'fi-easy': '"Kummankin pumpun arvot koskevat samaa käyntiaikaa"'} is exactly the one the cross-pump comparison of kilojoules needs (my earlier Polish item, now closed, B fixed).
- The new justification (gain in kJ per pump) matches the question the task now asks; the Kysytty line in solutions.md was changed to match, so task, solution and answer agree.
- "Efficiency tells the useful share, not the size of a loss in joules" is right; the contrast "B gains more percentage points, A gains more useful energy because it takes in more energy" is correct physics and a fair distractor-explaining point.
- The table data and the assumptions (input energy unchanged, the halved loss becomes useful) are unchanged; scope stays at one device's efficiency.
