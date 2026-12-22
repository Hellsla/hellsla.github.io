VERDICT: PASS
CONTENT-HASH: 5a51999700d56c70

## Blocking

## Polish
- inquiry.json `sovitus` solution, Sijoitus — 0,69315 : 0,01013 is 68,43, not the printed 68,45, which comes from the unrounded C — write C = 0,010127 1/s in the reading and the substitution; the answer 68,4 s stays.
- lesson.md, Eksponenttifunktion sovitus — "Todellisessa mittauksessa pisteet eivät ole täsmälleen mallin käyrällä" lacks the guardrail word "yleensä" (fi has it) — "eivät yleensä ole".

## Checked
- Rechecked the last edits only: mistake values 10,77, 36,06 and 10,02 h are right, and so are the feedbacks for 36,1 and 10,0 and the corrected one for 10,8 (ln 6 / ln 2 = 2,58 half-lives, ln 6 = 1,79); the new lines of lesson-answers.py compute them; the rounding reason is right. The number $e$ and "Neperin luku" are now linked correctly.
- `siirto` recomputed: ln 6 / ln 2 = 2,585, t = 15,536 h, answer 15,5 h right; at 15,5 h the activity is still 201 MBq, so the limit is kept. Tolerance accepts 15,2–15,8 h. Hints, law, conversion and the 12–18 h check are right.
- Iodine-131 stop box: 2,459 half-lives, 19,72 d, 18,2 % left; right.
- Symbols paragraph: A, N and λ were the mass number, neutron number and wavelength in fy8-8, as said.
- Number e: 2,718, and the two forms of the law are equal with λ = ln 2 / T½.
- N from mass: 1 g of Co-60 is 1,00·10^22 nuclei; m is said to be the isotope's mass.
- Worked example 97,65 MBq; λ(Tc-99m) 3,204·10^-5 1/s; error task 6,24·10^10, 31 %; P/Q 43 900 and 1459 half-lives, 97,7 % left.
- Own least-squares fit of Pa-234m: C = 0,010127, B = 5,54, T½ = 68,45 s; mistake values 98,7 and 71,8 right.
- Sim's generator run in Node: 1600/792/399/208; 7, 12, 13, 7, 10; 792, 800, 783, 815, 805, as the feedback says. sim.js read, not run in a browser.
- koe-1 to koe-3 isolate one parameter; each choice item has one correct option. The decay curve in the formula figure follows the law to scale.
