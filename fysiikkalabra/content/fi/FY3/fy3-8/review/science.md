VERDICT: PASS
CONTENT-HASH: 2f99e1922f4160a3

## Blocking

## Polish
- lesson.md:153 and inquiry.json `olomuodot` correct option and `check-3` model — the gas mechanism is given only as "hiukkaset lähes vapaita, joten … laajenee enemmän". That is fair at this level (C), but at constant pressure a gas expands because its faster particles push harder on the boundary until the pressure is back to the outside pressure, not because bonds are weaker. Consider adding half a sentence on this, pointing ahead to *Kaasujen tilanmuutokset*.
- lesson.md:265 — "jäätyessään se laajenee. Siksi jää kelluu ja järvet jäätyvät pinnalta": the lake freezes from the top mainly because of the 4 °C density maximum explained at line 155. Ice floating only keeps the ice on top. Suggest "Siksi jää kelluu ja jääkansi pysyy pinnalla".
- inquiry.json `johtopaatos` model — "Δl = 6,0 mm" and "12,0 mm" use mixed precision, while the predictions' feedback says 6,00 mm and 12,0 mm. Use the same form in both.
- inquiry.json `pred-3` Aino feedback — this uses the simulation's own assumption (equal particle size) as evidence, which is circular. The physical reason (temperature describes motion, not size; the mass and the particles are unchanged) is already in the last sentence and is enough on its own.
- inquiry.json `check-3` model — "noin sata kertaa": 3,4·10⁻³ / 3,6·10⁻⁵ ≈ 94. This is acceptable; "lähes sata kertaa" would be exact.

## Checked
- I recomputed every number in one script: the worked example (86,4 mm, 0,072 %, rough estimate 60 mm), pred-1 and pred-2 (6,00 and 12,0 mm, 0,0600 %), the olomuodot table (0,36; 2,1; 11; 34 cm³; air γ = 1/293 K), virhe (27,9 → 1,84 mm, factor 15, 0,7 %), siirto (44 mm; mistakes 0,044 and 110; glass ratio 41, with glass 43 mm), check-2 (23; mistakes 46 and 15,3; second column 23) and the exit ticket (21 mm). All agree.
- Rounding: the joint gap is rounded up to 87 mm as a minimum value, as the house rule requires. The limiting data are named correctly.
- Formula conditions (about 100 K for solids; a liquid's γ only near 20 °C) and γ ≈ 3α with its reason are stated where the formulas are used. The scope stays inside the FY3 content on thermal expansion.
- The micro-model (an asymmetric interaction, so a larger mean spacing; particle size unchanged) is consistent across the theory, the glossary, pred-3, check-3 and the figure.
- Water anomaly: the theory, check-1 and its distractor feedback are correct.
- sim.js: ΔT = T − 20, ΔL = αL₀ΔT, drawn ×100, amplitude ∝ √T. The `model` box says the spacing comes from the formula and the vibration is drawn symmetric. The slider range gives ΔT ≤ 100 K. The chart range and the "under 0,3 %" claim (largest is 0,23 %) are right.
- Experiments: exp-1 locks material and L0 and varies T. exp-2 locks material and T and varies L0. simState holds dT, dL and rel.
- Each prediction and choice has exactly one correct option. Every distractor's feedback names the actual error.
- Hole option figures (figures.py): the plate is scaled 102/85 = 1,20 and the hole 46/38 = 1,21, the same factor. The oval and smaller options show their intended errors.
- The table values (α and γ) match standard references.
