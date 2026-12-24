VERDICT: PASS
CONTENT-HASH: 1be560d98ac4a7fc

## Blocking
None. The earlier finding (s2 c, smallest speed rounded down) is fixed: the solution, the criterion, the answer value and the accepted range (11,4-12 km/h) now agree, and the exact 11,42 km/h is inside the 5 % tolerance.

## Polish
- s1 d) Järkevyys: the slit size is not given. NYT "Ero on paljon suurempi kuin raon koko, joten magneetti erottaa isotoopit varmasti." -> UUSI "Ero on useita senttimetrejä, joten kapea rako erottaa isotoopit."
- s4 e, tasks.json: the source of the spectrum is called "aihio" everywhere else, and "levyn" can be read as the window glass. NYT "mahdollisimman vähän levyn spektrin huipun aallonpituudella (a-kohta)" -> UUSI "mahdollisimman vähän aihion spektrin huipun aallonpituudella (a-kohta)".

## Checked
Full read in the earlier round (tasks.json, solutions.md, figures.json, figures.py, answers.py, all 6 figures; hash d65544249047ee3d), with my own calculation of s1 b-e, s2 a-c and e, s3 a-e, s4 a, c, d, e and s5 a-d. All agreed.

Delta f60eb315eb..HEAD, every change read:
- s2 c: the fix above, in solutions.md and tasks.json.
- s3 e: the force is about 710 times the normal one and 2,1 times the weight. Both are right.
- s4 e: the wavelength is now taken from part a (2,0 um), which the student has read there. The answer 362 nm is unchanged.
- s1 d, s2 a, s3 a-c, s4 a, c and s5 b: only words added to the answer sentences; quantities named correctly and the numbers unchanged.

No figure changed. practice.py check: OK. The built page was not opened in this round.
