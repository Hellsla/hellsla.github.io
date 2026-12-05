VERDICT: FAIL
CONTENT-HASH: d161bcd6b910c57d

## Blocking
- content/fi/FY1/fy1-1/exercises/exercises.json:169 (fy1-1-L1-11, option $10^{8}$) — A: the feedback calls a diameter of $7\cdot10^{-13}\,\text{m}$ "melkein ytimen kokoisen". The lesson and the glossary give a nucleus as $10^{-15}\ldots10^{-14}\,\text{m}$, so $7\cdot10^{-13}\,\text{m}$ is still about 50 to 700 times a nucleus. That is a wrong size picture in the lesson that teaches sizes. — Drop "melkein ytimen kokoisen", or write "silti noin sata kertaa ytimen kokoinen".

## Polish
- exercises.json (L1-11, options $10^{2}$ and $10^{8}$) — both feedbacks work out the atom size the option would need (right: $7\cdot10^{-7}$ m and $7\cdot10^{-13}$ m) but name no reasoning error. Only the $10^{4}$ feedback does ("viisi askelta luettu väärin"). Plan rule: name the faulty step, for example the exponents subtracted the wrong way round or added.
- solutions.md (L1-11, Arvio päässä) — $7\cdot10^{-5}$ is rounded up to $10^{-4}$ without saying why. Add "kerroin 7 > 3".

## Checked
- Recomputed: $N = 7\cdot10^{-5}/10^{-10} = 7{,}0\cdot10^{5}$, mantissa 7 → $10^{6}$. The extremes $4{,}5\cdot10^{5}$ and $1{,}1\cdot10^{6}$ both give $10^{6}$ (R2). The mantissa is outside 2,5…3,5 (R1). answers.py runs and its asserts hold.
- The assumption ranges hold up: hair $5\cdot10^{-5}\ldots10^{-4}$ m, H atom $0{,}9\ldots1{,}1\cdot10^{-10}$ m.
- Each wrong option's implied atom size is right: $7\cdot10^{-7}$ m (7000×), $7\cdot10^{-9}$ m (70×), $7\cdot10^{-13}$ m (143× smaller).
- Exactly one option is correct. The model $d_\text{hius} = N d_\text{atomi}$ is solved in symbols first, and the ratio idea is the lesson's own.
- Layout at 360 px passed in the deterministic checks.
- The hash was d161bcd6b910c57d at the start and at the end.
