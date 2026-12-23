VERDICT: PASS
CONTENT-HASH: 52c3c2b9c15ddec2

## Blocking
None.

## Polish
- k2 d, Principle: the condition v ⊥ B is attached to the wrong claim. The magnetic force is always perpendicular to both v and B; v ⊥ B is what makes the path a circle.
- k2 a: the task now says Δ(r²) ≈ 2rΔr, but the model answer writes it with "=".
- k2 c, Reasonableness: ± 1 mm is 1.5–2.6 % of the radii 66–38 mm, not "2–3 %" (not in the diff).
- k7 c: the accepted quadrature alternative stands only in the rubric; it could also be under "Hyväksytään myös".
- k7 d, Reasonableness: skin at 33 °C is called "an object at room temperature".

## Checked
- Scope: delta, git diff from 79fb969f2e in tasks.json and solutions.md. Tasks k1, k5 and k6, which the diff does not touch, were not recomputed.
- k7 c: the sum of the relative uncertainties at 2200 K is 0.0227 + 0.0119 = 0.0346 (text 0.035); 3.3 % at 3000 K, so the rubric's 3–3.5 % holds. Quadrature gives 2.3–2.6 %, as the rubric says. The deviation 4.8 % exceeds both, so the conclusion stands with either method. Formula, substitution, answer and rubric agree.
- k7 c, source of error: emissivity falling with wavelength shifts the peak shorter and makes b too small. The direction is right.
- k2 a: the added relation is correct for small Δr and gives ± 0.076, 0.092, 0.108, 0.118 and 0.132 · 10⁻³ m², as in the solution and the rubric.
- k2 graph: only the two labels moved. The guides still meet the line at (80; 1.4) and (240; 4.3), slope 1.81 · 10⁻⁵ m²/V, e/m = 1.72 · 10¹¹ C/kg. Checked from the SVG coordinates, not from a rendered image.
- k2 common errors: "estimated from one point" is a real error and agrees with part c.
- "Magnetic flux density" in k2, k3 and k4: the right name for B. k4 b recomputed 0.0516 T, k3 a 0.30 V.
- The numbers in tasks.json and solutions.md (figures excluded) are the same as in the Finnish exam (script). practice.py check: OK, 120 points.
- Hash 52c3c2b9c15ddec2 at the start and the end.
