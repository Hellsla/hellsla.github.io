VERDICT: PASS
CONTENT-HASH: 33cae3bb736eb064

## Blocking
None.

## Polish
- figures.json, fy8-s3-gm alt text: says "Mittanauha", but the figure draws dimension lines, no tape measure.
- solutions.md s1 "Hyväksytään myös": "Sitten ne verrataan annettuihin aallonpituuksiin" → "Sitten niitä verrataan …".
- s2 d Periaate and task text (carried): "kuinka suuri osa lämmöstä muuttuu sähköksi" → "kuinka suuri osa lämpönä siirtyvästä energiasta …".
- s3 c Kysytty (carried): names the more uncertain point and leaves out the other cause of uncertainty, unlike the task.
- s3 b tick 4 detail (carried): omits the ratio of two distant points, which the tick accepts.

## Checked
- Scope of reading: I read every line of tasks.json and solutions.md that differs from the Finnish set and compared it with the Finnish line. The Finnish side was read with its formulas masked; the numbers were compared by script. The identical lines I did not reread: they were read by the fi science reviewer (PASS, content/fi/FY8/sovella/review/science.md, hash 888c466401bf04cb) and matched to this set by diff. My own diff found no differing line missing from my list.
- Meaning: the differing lines say the same physics as the Finnish ones, in shorter sentences. The added explanations (ionisaatio, hyötysuhde, painotuskertoimet, annosnopeus, fissio and others) are right for the level.
- Numbers: the same as in Finnish in every differing passage; some only sit in a neighbouring paragraph, and "helium-4" is written once more.
- Own script from the task data, mine / task: s1 a 295.9/296 nm, b 1193/1190, d 1107/1110 nm; s2 a 5.594/5.59 MeV, b 3.52/3.5 kg and 83.3/83 %, d 1791/1790 W and 98.5/98 W, e 0.566/0.57 mSv; s3 b 1.31/1.3 cm, d 36.3/36 cm and 0.23/0.2 µSv/h; s4 b 7.16/7.2, c 135 s after 1 s, d 270 s; s5 a 3.67/3.7 %, c 3.49/3.5 a.
- Points equal the criteria in every part (84 in all); practice.py check: OK.
- Figure fy8-s3-gm in s3 b, judged from its code, not rendered by me: r runs from the source to the window, d from the window to the detection point inside the tube, r + d over both, as in R = K/(r + d)². No value of d is given, and it says it is not to scale. The easy alt text matches the Finnish.
- The hash was the same at the start and the end.
