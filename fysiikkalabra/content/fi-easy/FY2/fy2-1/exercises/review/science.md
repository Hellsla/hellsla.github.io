VERDICT: PASS
CONTENT-HASH: 564132794bda9939

## Blocking
None.

## Polish
- exercises.json:373 (L3-02 mistake feedback) — "lämmöksi muuttunutta": the task says lämpöenergia — "lämpöenergiaksi muuttunutta energiaa" (C).
- exercises.json:52, 230 (L1-05, L2-02 mistake feedback) — "kitkan energian": friction has no energy — "kitkan lämpöenergiaksi muuttaman energian" (C).
- solutions.md:320 (L3-05) — "Lämpöenergiaa ei saa takaisin hyödylliseen muotoon" is too absolute: in L3-03 thermal energy becomes electricity — "on vaikea saada takaisin" (C).

## Checked
- Both Blocking findings of the previous report are fixed: exercises.json:32 (L1-03) now says "lämpöenergia kohtaan B asti", exercises.json:361 (L3-01) "lämpöenergiaa kohdassa B"; both agree with the figure (100 J at B, 200 J at C) and the solutions.
- L1-11 recomputed: 16.2 MJ/kg · 1 kg = 1.6·10^7 J for one log; four logs 6.5·10^7 J (6·10^7 J in the head estimate); 0.8–1.5 kg logs give 5.2–9.7·10^7 J; order of magnitude 10^8 J.
- The changed feedback on 10^7 J names both real routes to that option (one log only; 6·10^7 J rounded down) and corrects both; it agrees with the correct option's feedback and the solution (6.5 is above √10).
- One correct option; 10^5 J (kJ/kg read, 6.5·10^4 J) and 10^9 J (10 kg logs, 6.5·10^8 J) are wrong for the reasons given.
- Task, answer, solution and answers.py are outside the diff, as approved.
- Hash the same at the start and the end.
