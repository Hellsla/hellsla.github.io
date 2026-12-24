VERDICT: PASS
CONTENT-HASH: aa4afd9432d5afb9

## Blocking
None. Both earlier findings are fixed: k1 e (air drag on the slow magnet is small, so it does not explain the difference) and k2 b (radius about 6,6 cm at 240 V).

## Polish
- k1 e): NYT "ja nopeus pysyy vakiona" -> UUSI "ja nopeus on lyhyen alun jälkeen lähes vakio".
- k2 d) Periaate: the magnetic force is perpendicular to the velocity and the field at every angle. Delete ", kun nopeus on kohtisuorassa kenttään".
- k3 a) Järkevyys: NYT "noin kymmenesosa voltista" -> UUSI "muutama kymmenesosa volttia" (the result is 0,30 V).
- k3 d): the rubric asks for "tekee negatiivista työtä", which the model answer never says. NYT "Oikeassa tilanteessa magneettinen voima vastustaa liikettä." -> UUSI "Oikeassa tilanteessa magneettinen voima vastustaa liikettä ja tekee negatiivista työtä."

## Checked
Full read in the earlier round (tasks.json, solutions.md, figures.json, figures.py, answers.py, all 4 figures; hash ae032786194f55cd), with my own calculation of k1 d, h, i; k2 a-c; k3 a, c, d; k4 a-c; k5 a-c; k6 a-d; k7 b-e. All agreed.

Delta f60eb315eb..HEAD, every change read:
- k1 c: currents and distance named; the formula and the answer F are unchanged and right.
- k1 e and k2 b: the fixes above.
- k3 text: parallel rails in the plane of the paper, one above the other. This fits the field into the page, the current upwards in the rod and e = vBl.
- k5 d Periaate: path difference written correctly.
- k6 d: at half the power the loss is a quarter. Right, as the loss goes as the square of the current at constant voltage.
- k7 graph: the label (2,0; 550) has moved below the line. Looked at the rendered figure: the label still belongs to the right point.
- k4 graph description: 6,25, 12,5, 18,75 and 25 ms match T = 25 ms and the peak 17,5 V.

practice.py check: OK.
