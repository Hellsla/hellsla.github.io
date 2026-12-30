VERDICT: PASS
CONTENT-HASH: 912b7ad8b9c5772a

## Blocking

## Polish
- solutions.md:21 (s1 b): the maximum 1193 is answered "enintään noin 1200", rounded above the limit. Fix: 1190, which tasks.json:53 and :66 already use.
- tasks.json:378 (s3 a): "Todennäköisin syy on, että mitattu etäisyys r ei ole etäisyys putken havaintokohtaan" cannot be seen from the part a data; the solution offers it only as an example. Fix: "Yksi mahdollinen syy on".
- tasks.json:633 (s5): "loput 99,274 %" with 0,720 % sums to 99,994 % (U-234 is missing). Fix: "lähes kaikki loput (99,274 %)".
- solutions.md:72 (s2 b): "Jokainen hajoaminen tuottaa lämpöä Q". Fix: the released energy Q becomes internal energy of the fuel.
- solutions.md:389 (s4 d): 270 s and 271 s for the same time in one answer. Fix: one value, about 270 s.

## Checked
- Read by me, every line: the packet's tasks, solutions, rubrics and course scope, and figures.json.
- answers.py and figures.py at the packet's end were not re-read here: a script comparison showed them identical to the fi and en packets, where I read them in full.
- Recomputed in one script with own formulas, all agree: s1 2.22 and 1.97 eV, 296 nm, 1107 nm; s2 5.594 MeV, 3.52 kg, 1790 W, 98.5 W, 0.57 mSv; s3 line fit d 1.3 cm, K 3.15e4, r 36.2 cm; s4 q 7.16, 135 s and 270 s; s5 3.67 %, 3.49 a, about 6 t.
- Points and criteria add up in every part; the simplified sentences keep the physics of the Finnish set.
- Other correct methods are accepted; no later-course physics; invented data are labelled as such.
- Not checked: figures were judged from code and alt texts, no rendered page was seen; outside facts (Oklo, probe power, regulations) were not verified against sources.
