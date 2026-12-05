VERDICT: FAIL
CONTENT-HASH: c6652eb023bede89

## Blocking
- content/fi-easy/FY1/fy1-1/exercises/exercises.json:169 (fy1-1-L1-11, option $10^{8}$) — A: "melkein ytimen kokoinen" is wrong by about two orders of magnitude: the implied atom $7\cdot10^{-13}\,\text{m}$ is $70\ldots700$ times a nucleus ($10^{-15}\ldots10^{-14}\,\text{m}$, the glossary's value); on the lesson's power-of-ten axis it lies about halfway between atom and nucleus. In a task about orders of magnitude this leaves a wrong picture. — Drop the clause, or write e.g. "noin sata kertaa ydintä suurempi, mutta yli sata kertaa vetyatomia pienempi".

## Polish
- exercises.json:156 and :169 (options $10^{2}$, $10^{8}$) — the feedback computes the consequence (the implied atom size) but names no reasoning error that would produce the option; only $10^{4}$ points to a misread exponent difference. The plan asks the feedback to name the faulty step (e.g. $10^{2}$: hair taken as $10^{-8}\,\text{m}$ or the division of exponents done wrong). Pedagogy may judge this further.

## Checked
- Recomputed in one script: $N = 7\cdot10^{-5}\,\text{m} / 10^{-10}\,\text{m} = 7\cdot10^{5}$, mantissa 7 → $10^{6}$ (R1: mantissa outside 2,5…3,5).
- R2: hair $5\cdot10^{-5}\ldots10^{-4}\,\text{m}$, atom $0{,}9\ldots1{,}1\cdot10^{-10}\,\text{m}$ give $4{,}5\cdot10^{5}\ldots1{,}1\cdot10^{6}$, all $10^{6}$; ranges are defensible (typical hair 50–100 µm; H atom ≈ $1\cdot10^{-10}\,\text{m}$, as the glossary).
- Exactly one correct option ($10^{6}$), matching `answer`; every distractor is really wrong.
- Distractor numbers: $10^{2}$ → $7\cdot10^{-7}\,\text{m}$, 7000 × too large (bacterium-sized, fair); $10^{4}$ → $7\cdot10^{-9}\,\text{m}$, 70 × too large; $10^{8}$ → $7\cdot10^{-13}\,\text{m}$, 1/140 of the atom ("yli sata kertaa pienempi" right).
- Solution: model $d_\text{hius} = N d_\text{atomi}$ solved symbolically first, rounding rule "kerroin yli 3" matches the glossary's *suuruusluokka*; Järkevyys is a real range check.
- Inside FY1 scope (powers of ten, ratio $k$ from the lesson).
- answers.py assertion matches my values; hash the same at start and end.
