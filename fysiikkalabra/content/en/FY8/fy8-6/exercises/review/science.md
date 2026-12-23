VERDICT: PASS
CONTENT-HASH: 4d19980fecd26a5b

## Blocking

## Polish
- lessons/FY8/fy8-6/answers.py:25 — the comment still ends "-> 0,0625 eV" while the shown answer is 0.06 eV — update the comment when the file is next edited (carried over).

## Checked
- Read (English): the diff since the passed version (five new `mistakes`, two colour names); exercises.json in full; the solutions of L1-01, L1-04, L1-05, L2-04, L2-07, L3-03 and L3-04; answers.py. The other solutions are unchanged and were not read again.
- Answers, units and tolerances are the same as in the Finnish set.
- Mistake values recomputed: L1-01 1.95 (eV); L1-04 hc/1.42 in nm = 1.399e-16; L1-05 4.10e-15/e = 25 593; L2-04 hc/(e x 110 nm) = 11.27 eV; L3-03 15 mW/20 mA = 75 %.
- Each feedback names the error that gives its number (unit, joules for the gap, dividing by e, energy of the wavelength difference, power against current), and none gives the answer away.
- The answer check (`flJudge` in templates/virhe.js) answers "no" for all five, so each feedback can show.
- The answers of those tasks recomputed: 3.124e-19 J, 873.2 nm, 6.568e-34 J s, 0.5413 eV, 22.08 %; the solutions reach the same values.
- L3-04 table: 590 nm yellow and 570 nm yellow-green are right, and 590 nm is yellow in L3-01 too. No wavelength or voltage changed; my fit still gives 4.208e-15 V s, -0.062 V and h = 6.742e-34 J s, and the solution names neither colour.
