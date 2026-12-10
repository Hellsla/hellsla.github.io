VERDICT: PASS
CONTENT-HASH: cca5a03ce618c26d
SCOPE: delta added-exercise from 78e62a186299e842 base 80871a5bf658

## Blocking

## Polish
- solutions.md (L2-11 Kohta c): "kuten artikkelissa Säteilyturvakeskuksen asiantuntijakin sanoo" (carried). Write "kuten artikkelikin toteaa".
- solutions.md (L2-11 Kohta d): "Kumpaakaan ei markkinoinnissa ole esitetty" (carried). Add "artikkelin perusteella".
- exercises.json fy7-9-L1-10, correct option feedback: "$\lambda_\text{max} = b : T$, eli $\lambda_\text{max} = b : T = …$" repeats itself. Drop the first clause.
- exercises.json fy7-9-L1-10, $10^{-8}$ feedback: $9{,}3\,\text{nm}$ lies at the extreme-UV / soft X-ray border. "röntgensäteilyä" is loose; "äärimmäistä ultraviolettia tai pehmeää röntgensäteilyä" is exact.

## Checked
- Added fy7-9-L1-10: Wien's law $\lambda_\text{max} T = b$ fits. The task states the condition that skin radiates approximately as a black body in the IR, and gives $T$ in kelvins.
- Recomputed: $b/310\,\text{K} = 9{,}35\cdot10^{-6}\,\text{m}$, giving $10^{-5}\,\text{m}$ (both conventions). R2: $303\ldots313\,\text{K}$ gives $9{,}26\ldots9{,}56\,\mu\text{m}$, the same decade. R1: the mantissa 9,35 is outside 2,5…3,5.
- Distractors: Celsius 37 gives $7{,}8\cdot10^{-5}$, so $10^{-4}$. $bT$ gives $0{,}90\,\text{m}$, so $10^{0}$. µm read as nm gives $9{,}3\cdot10^{-9}$, so $10^{-8}$. All feedback numbers are right, and exactly one option is correct. "310 K on kahdeksan kertaa 37" holds loosely (the ratio is 8,4).
- The solution is symbolic first, and its reasonableness check (IR, the thermal camera band) is right and consistent with the lesson's 307 K, 9,4 µm.
- answers.py asserts run and pass. The hash was the same at the start and the end.
