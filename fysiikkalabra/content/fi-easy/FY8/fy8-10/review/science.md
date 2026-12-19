VERDICT: PASS
CONTENT-HASH: d90cef95c6db36b6

## Blocking

## Polish
- assets/sims/fy8/fy8-10/sim.js:99 — the red pointer swings towards the heavier pan, but a pointer hanging rigidly from the beam swings towards the lighter pan (cosmetic) — use `G.cx + 70*s*Math.sin(tilt)`.
- lesson.md:79 — "Kun kappaleen energia muuttuu ... sen massa muuttuu" also reads as true for the kinetic energy of the body as a whole — write "levossa olevan kappaleen (sisäinen) energia".
- lesson.md (Esimerkki, Järkevyys) — "noin 0,8 % ... kuten ytimillä yleensä", but the table gives 0,60 % (Li-7) to 0,95 % (Ni-62), and 0,12 % for H-2 — write "noin 0,6–0,9 %" or leave out "yleensä".

## Checked
- Recomputed: all 32 Δm, E_B and E_B/A (H-2 1,112; He-4 7,074; Li-7 5,607; C-12 7,680; O-16 7,976; Fe-56 8,790; Ni-62 8,795 is the largest; Ag-107 8,554; Pb-208 7,868; U-238 7,570 MeV; E_B 1801,7 and 492,3 MeV); the shares 0,76 % and 0,81 %; 1 u = 931,49 MeV (931,9 MeV with four-figure constants); 1 g gives 9,0·10^13 J.
- U-238 alpha: 0,004583 u gives 4,27 MeV. Po-210: 0,005806 u gives 5,408 MeV; the mistakes 3734, −5,408 and 0,005806 are right; the alpha particle's share is 5,30 MeV. Electron bookkeeping is right for alpha decay, β− and β+ (2m_e).
- Etsi virhe: 92,16 MeV against 8,28·10^18. Check 3: a ratio of 9,95·10^-11, against 1,9·10^-5 and 9·10^-4, so 2·10^5 to 9·10^6 times larger. Exit ticket: 7,85 and 8,55 MeV. Pysähdy boxes: 0,0990 u, 1,9 MeV and 5 MeV.
- Figures: the 32 kayra points lie within 0,5 px of the table values; the massat and reaktio bars match their truncated scales; kayra-points supports Check 2.
- Predictions and checks: exactly one correct option each; the distractors' feedback gives the right model values and mechanism.
- Experiments: `ydin` is the only parameter; the value keys match NUC; simState gives dm, EB and EBA.
- Sim: the same AME2020 table and formulas as lesson-answers.py; the boxes call the readings model values and state the exaggerated tilt and the electron-binding simplification.
- Electron binding energy (U about 0,76 MeV) is less than 10^-3 of the nuclear E_B, so the claim holds. Scope: within FY8.
