VERDICT: PASS
CONTENT-HASH: be8fe05322095da7

## Blocking

## Polish
- lesson.md:278 (Summary) — "For a plank on two supports $N_1 r_1 = N_2 r_2$" leaves out the condition the theory states: an unloaded uniform plank. With a box on it, the distances must be measured from the common centre of mass — add "with no other load".
- lesson.md:158 vs inquiry.json tarkistus-2 — "In this chapter an anticlockwise moment is positive", but the seesaw solution and its figure take clockwise as positive. Both are valid; reword line 158 to say that the choice is free.
- inquiry.json koe-2 intro — the negative $N_1$ in the table at $3.6\,\text{m}$ is explained only in the closed model box; a clause "a negative value means toppling" would help.

## Checked
- One script recomputed everything with my own formulas:
  - log 588.6/392.4/196.2 N
  - koe-1 98.1/98.1, 78.5/117.7, 49.1/147.2 N
  - koe-2 N1 78.5, 47.1, 15.7, 0, −15.7 N; limit 3.5 m from moments about support 2
  - error task 78.5/117.7 N
  - bolt 1079.1 N (two reference points); mistakes 1962, 981 and 882.9 N (the last also equals G + F_d, so its feedback holds)
  - seesaw 294.3/188.4/235.4 N; 3/4 split; recall 40 Nm
- Tipping figure: b/h 1.0 and 0.375 against tan 30° = 0.577, plumb lines on the correct sides, sliding excluded.
- Couple, component, plank, log and error figures and the board and seesaw model figures (en labels via figures.json): directions, sense of rotation and arrow lengths are right and to scale. The error figure has only the intended error.
- sim.js implements the `calc` model, with toppling when N < 0. Capture: 261.6/130.8 N correct. The only change since the last pass removes a legend line.
- Experiments: initial values are inside the control ranges, the locked parameters isolate the varied one, and simState gives N1, N2, xpp and kaatuu.
- Every choice item has exactly one correct option, and the distractors' feedback is right. The model answers and exit ticket agree with the theory.
- Scope: FY5 "tasapaino kiertymisen suhteen", with no angular quantities.
