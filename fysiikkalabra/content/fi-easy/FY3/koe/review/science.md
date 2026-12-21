VERDICT: PASS
CONTENT-HASH: 49e48307b5382196

## Blocking
None.

## Polish
Translation only:
- fy3-k6 a (rubric, second criterion): "kasvattaa … vuorovaikutusenergiaa, koska molekyylejä irtoaa" turns the Finnish "irrottamalla" (by detaching) into a reason. The solution's wording is better: "Energia irrottaa … ja kasvattaa …".
- figures.json, fy3-k1-work (aria-label): "pienenee tasaisesti nollaan, kun matka on 5,0 m" can be read as the fall happening at 5,0 m. Clearer: "ja on nolla, kun matka on 5,0 m".

Same in the approved Finnish exam, so a fix belongs in every language:
- fy3-k5 d: the limit 51,8 m is rounded up to 52 m, although an "enintään" value is rounded down (NOTES §2). At 52 m the pressure is 167 kPa, below the boiling limit 169 kPa. "Enintään noin 51 m" is safe; the tolerance accepts both.
- fy3-k4 a: the answer "noin 920 kJ" is said to have three significant figures (922 kJ has).
- fy3-k7 b: direct electric heating uses exactly three times the electricity (20,3 and 6,78 MWh), not "lähes kolme kertaa".
- fy3-k6 e: the conclusion ("Koska virhelähteet …") has run into the last list item.

## Checked
- Compared tasks.json with the Finnish exam field by field: structure, points, answers, tolerances, `correct` indices, criteria keys and tags are identical; only texts differ. Rubric sums match the part points (120 offered, maximum 70).
- Compared solutions.md line by line: all numbers, units and formulas are identical, and both model graphs are the same apart from the aria-label. The four figure descriptions carry the right numbers.
- Added explanations (hydrostaattinen paine, absoluuttinen nollapiste, nesteytyä, systemaattinen virhe, merkityksetön kitka, absorboi, U-arvo) are correct at FY3 level and reveal no answer. Each multiple-choice item still has exactly one correct option.
- Recomputed the calculated answers of fy3-k2–k7 with my own formulas: k2 −272,9 and −282,4 °C; k3 130,4 kPa, 0,0535 mol, 5,12 cm, 26,7 J, 66,3 J; k4 922 kJ, 47,7 %, 45,6–50,1 %, 252 kJ; k5 15,1 cm, 325 kPa, 51,8 m; k6 277 W, 7,61 min, 316 kJ/kg; k7 2420 W, 20,3 and 6,78 MWh, 748 kWh, 112 €, 80 a, 284 and 296 kg. All agree with answers.py. The Osa 1 values were checked by reading.
- Scope stays within FY3; invented data is marked as invented.
- practice.py check: OK. Hash the same at the start and the end. The built page was not viewed.
