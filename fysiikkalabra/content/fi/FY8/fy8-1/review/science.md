VERDICT: FAIL
CONTENT-HASH: a7ab505ff06118f4

## Blocking
- lesson.md:12 — A (consistency): "natriumilla se on noin $2{,}3\,\text{eV}$" contradicts the new value 2,36 eV used everywhere else in the lesson (2,36 rounds to 2,4, and 2,3 eV would give λ₀ = 539 nm, not 525 nm) — write $2{,}4\,\text{eV}$ or $2{,}36\,\text{eV}$. The glossary entry *irrotustyö* (glossary.json, "noin $2{,}3$") needs the same change.
- lesson.md:186–188 — A (consistency): the pysähdy box gives sodium $W = 2{,}3\,\text{eV}$, the old value, while the example, simulation and exit ticket use 2,36 eV — use $2{,}4\,\text{eV}$: $3{,}0 - 2{,}4 = 0{,}6\,\text{eV}$ and $6{,}0 - 2{,}4 = 3{,}6\,\text{eV}$, "kuusinkertaiseksi" instead of "yli viisinkertaiseksi".
- lesson.md:38 (figure "energia", pics/fy8/fy8-1-energia.webp) — A: the text alternative says "mittakaavassa" with W = 2,36 eV, 525 nm and 0,70 eV, but the picture was not redrawn. Measured from the violet arrow (469 px = 3,06 eV), the W line is at 348 px = 2,27 eV and the blue bracket 121 px = 0,79 eV; correct are 361 px and 108 px. The green arrow also keeps its 544 nm colour — move the dashed line, green arrow tip, W bracket top and blue bracket foot to image y ≈ 234 (now 247), and recolour the green arrow to #3fc600.

## Polish
- lesson.md:257 — "alle noin $286\,\text{nm}$" and "valon intensiteetti määrää irtoavien elektronien määrän" hold for one colour with $hf \geq W$; the condition stands in the theory (C).

## Checked
- One script recomputed every number of the text, inquiry.json, exit ticket and lesson-answers.py from Na 2,36, Mg 3,66, Zn 4,34 eV with my own formulas; apart from the items above all agree.
- λ₀ Na 525,4 nm, Zn 285,7 nm; f₀ 5,71 and 10,49 · 10¹⁴ Hz; worked example 0,702 eV; siirto 652,6 nm; tarkistus-2 2,76 eV.
- Figure "kuvaaja" is redrawn to scale: both f₀ points, both end points and the slope triangle.
- Koe 1–3: controlled variables isolate the varied one; simState gives E, Ek, n; at 525 nm hc/λ = 2,362 eV, so electrons still leave, at 530 nm none.
- Predictions, virhe, tarkistus-1: one correct option each; feedback numbers follow 2,36 and 4,34 eV.
- sim.js: emission iff hc/λ ≥ W, E_k,max = hf − W, n = 0,4·I; model box states the limits.
- Scope: within FY8; no de Broglie.
