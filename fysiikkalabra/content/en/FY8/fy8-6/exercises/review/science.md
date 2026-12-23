VERDICT: PASS
CONTENT-HASH: 381254eaabf7c7d1

## Blocking

## Polish
- lessons/FY8/fy8-6/answers.py:25 — the comment still ends "-> 0,0625 eV" while the shown answer is 0.06 eV — update the comment when the file is next edited.

## Checked
- Hash 381254eaabf7c7d1 at the start and the end. Only the diff since the passed version was judged.
- L2-07 recomputed: hc/e (1/620 nm - 1/640 nm) = 0.0625 eV. Wavelengths off by 0.5 nm in opposite directions give 0.0594 and 0.0656 eV, so "0.059...0.066 eV" is right and one significant figure (0.06 eV) is justified.
- Tolerance 0.05 with the check in virhe.js: the shown answer 0.06 gives a half-unit band of 0.005 eV, so 0.0575-0.0675 eV is accepted. That covers 0.06, 0.0625, 0.063 and the whole stated range; 0.03 alone would have been narrower than 0.06 needs. No wrong-method value falls in the band.
- Answer, Substitution, Reasonableness (about 0.06 eV, 3 % of 1.97 eV), exercises.json and answers.py agree.
- Blue LED solution: two sentences joined, 0.1 V unchanged. figures.json: added alt texts of the I(U) option graphs describe the curves without physics errors.
