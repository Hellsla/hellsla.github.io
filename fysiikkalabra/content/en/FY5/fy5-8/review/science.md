VERDICT: PASS
CONTENT-HASH: 3b2f0c6e70723114

## Blocking
- None.

## Polish
- Formula label "potential energy of a harmonic oscillator": the text and glossary say elastic potential energy, and LOPS says the potential energy of a harmonic force. Use one of those.
- check-3 `fbd_equations`: x is both the axis and the extension (kx − F_μ = 0). Δl or "extension x" would remove the double meaning.

## Checked
- Full review (sim code changed). Hash identical at the start and end.
- Models: F = −kx with its origin at the rest length; for a horizontal spring that is said to be the equilibrium position; the linear limit is stated (theory, glossary, sim box). F and F_v are a third-law pair everywhere (pari, misconception, summary, virhe, check-3, exit). E_p is the triangle area for slow stretching. The fitted line through the origin is justified, and the slope is read from the line.
- Recomputed in one script, all agree: spring B ±2.5/±5.0/−10 N and 0.0625/0.250/1.00 J; k_C 80 N/m (A 20, B 50); the gradient figure gives 40 N/m (pixel scale 39.9, so to scale); worked example 392.4 N/m and 0.1766 J (rounded to 3.9·10² N/m and 0.18 J; the triangle check agrees); mittaus least squares 29.95 N/m (free fit 29.98, intercept ≈ 0), so 30 ± 7 % holds, and mistakes 0.30 and 3.06 are right; pinball 3.354 m/s with E_p = E_k = 0.45 J, and mistakes 4.743/0.1061/335.4 are right; check-2 +10 N; check-3 0.15 m with N ≈ 59 N; exit 1.0 J; pysähdy 0.90 J.
- Assessment: each choice item has one correct option, and every distractor's feedback says why it is wrong. In the virhe figure F₁ ≈ G and F₂ is drawn onto the top face, so that is the only error.
- Figures: suunta (directions consistent, marked not to scale), pinta-ala (4E_p geometry correct), the worked example's FBD (G = F, two interactions).
- Simulation: F = −kx, F_k = kx, F_v = kx, E_p = ½kx²; arrows correct for pulling and pushing; the graph range covers 16 N; simState gives F, Fk, Fv, Ep, and the adapter gives x and jousi, so each experiment isolates its varied parameter. Its limits are stated.
