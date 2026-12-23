VERDICT: PASS
CONTENT-HASH: 975574b022a474cf

## Blocking

## Polish
- s2 d Periaate (solutions.md:93, carried): "kuinka suuri osa lämmöstä muuttuu sähköksi" — "kuinka suuri osa lämpönä siirtyvästä energiasta muuttuu sähköksi".
- s3 b (carried): `graph_read` (two points on the fitted line) and Hyväksytään myös (two distant data points) should say the same.

## Checked
- Delta review: only three wordings changed since the version passed (6da4ab8119e65683, recomputed from the commit before 3bba3ef06ed). answers.py and the figures are unchanged. The unchanged text was not reviewed again in full.
- s5 a Järkevyys: "Uraani-238:aa oli vain noin kolmanneksen nykyistä enemmän, koska sen puoliintumisajasta on kulunut alle puolet" is right: 2,0 · 10^9 : 4,47 · 10^9 = 0,447 half-lives, and 2^0,447 = 1,364. With uranium-235's factor 7,16 the share grows 5,1-fold (0,72 % → 3,7 %), as the text says. The old sentence did not give this comparison.
- s5 c Järkevyys: only punctuation changed. 4,73 · 10^17 J, 1,48 · 10^28 fissions and 5,8 t agree with the text's 4,7 · 10^17 J, 1,5 · 10^28 and 6 t.
- s3 d: the student's claim "Sitä kauempana säteilyturvallisuutta ei siksi tarvitse ajatella" is still a wrong inference, and the solution (r = 36 cm, 0,23 µSv/h; the radiation does not stop) answers it.
- One script recomputed the main results of s1–s5 from the task data with my own formulas; they agree with answers.py.
- The numbers are the same as in the Finnish set, except the extra "4" of "helium-4". The rubric totals 84 points (practice.py check OK).
