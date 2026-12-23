VERDICT: PASS
CONTENT-HASH: 96eac75a0ed5d84b

## Blocking

## Polish
- s3 b (carried): the `graph_read` detail (two points on the fitted line) and Hyväksytään myös (two distant measuring points) should say the same. Add the data-point route to the criterion.
- s2 c (carried): "Hundreds of millions of kilograms" of uranium; the calculated figure is 1.8 · 10^8 kg, so "nearly two hundred million kilograms" is closer.

## Checked
- Delta review: only wording changed since the version passed (216bb159e1ef640d, recomputed from the commit before 3bba3ef06ed). answers.py and the figures are unchanged. The unchanged text was not reviewed again in full.
- s1 c, solution and criterion: "A collision de-excites the atom", with the energy going to another particle and no photon, is right and clearer than "releases the excited state".
- s2 c: the half-life ratio 4.47 · 10^9 : 87.7 = 5.1 · 10^7, as stated.
- s2, common mistakes: "reduced linearly, for example by 14/87.7 of a half" is now the real mistake: it gives the factor 0.920 instead of the correct 0.895.
- s3 d: 3.0 µSv/h · (10/36)² = 0.23 µSv/h; r = 36.2 cm.
- s4 c and d: 135 s and 271 s after the changed sentences, that is 2.3 min and 4.5 min; both are of the order of the "about three minutes given by more accurate models", which solution and criterion now say alike.
- One script recomputed the main results of s1–s5 from the task data with my own formulas (296 nm, 1200, 1107 nm; 5.594 MeV, 3.52 kg, 83 %, 1791 W, 0.57 mSv; the line, d = 1.3 cm; 7.16; 3.7 %, 3.5 a, 83 000 half-lives). They agree with answers.py.
- The numbers of tasks.json and solutions.md are the same as in the Finnish set (476 and 923). The rubric totals 84 points (practice.py check OK).
