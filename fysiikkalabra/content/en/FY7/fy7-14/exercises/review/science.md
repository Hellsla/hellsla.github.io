VERDICT: PASS
CONTENT-HASH: 44f9c78910463667

## Blocking

## Polish
- content/en/FY7/fy7-14/exercises/solutions.md:47 — $\frac{1{,}00}{n_\text{c}}$ still has a decimal comma in the English text. Write $1.00$ (carried over from my previous report).

## Checked
- New fy7-14-L2-09, recomputed with my own formula: d = λ/(4n) = 550 nm / (4 · 1.38) = 99.6 nm = 9.96e-8 m, so the order of magnitude is 10^-7 m. Exactly one choice is correct.
- Physics of L2-09: air (1.00) < coating (1.38) < glass, so both reflections invert and the thinnest destructive condition is 2nd = λ/2. Normal incidence and the thinnest coating are stated in the solution.
- L2-09 distractors recomputed: the nm unit dropped gives 99.6 m (10^2); nm read as µm gives 9.96e-5 m (10^-4); d = λ gives 5.5e-7 m (10^-6). The wrong reason λ/4 = 137.5 nm is rightly called the same decade but wrong physics, because the quarter wavelength is the wavelength in the coating.
- The solution has given values, the principle, symbols first, the conversion, a closer calculation, the rounding rule, and a real check: 500–600 nm gives 9.06e-8 to 1.09e-7 m, the same decade. The ratio 99.6/550 = 0.18 is right.
- answers.py: `ref`, `lo`, `hi`, the `wrong` dict and the asserts implement the same physics and reproduce my values.
- Redrawn pick figures (L1-06, air/film/air): the λ/2 markers sit where each option says. pick-up (upper surface only, 1.00 → 1.33) is the one correct option, and every distractor's feedback is right. "Regardless of the direction of incidence" is a fair simplification at this level (C).
- Hash the same at start and end.
