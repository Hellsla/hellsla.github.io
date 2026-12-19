VERDICT: PASS
CONTENT-HASH: 1c56b864f97e3c40

## Blocking

## Polish
- inquiry.json:306 (virhe, correct feedback) — "kulmakerroin $\tfrac{h}{e}$ pysyy samana" overstates it: the chapter's own data have offsets −0,06…−0,12 V, intercept −0,05 V and slope 2 % below h/e, and lesson.md says that because the offset varies "kokeellinen kulmakerroin voi poiketa". — write "kulmakerroin muuttuu vain vähän", as the option text itself says ("ei silloin juuri muutu").
- lesson.md:17 — "kahdesta erilaisesta puolijohteesta" can suggest two different materials; the n and p regions are usually the same semiconductor, doped differently. — "kahdesta eri tavalla seostetusta puolijohdealueesta" or "puolijohteen kahdesta erilaisesta alueesta".
- lesson.md:220 (sovitus alt text) — says the dashed line "leikkaa pystyakselin", but the drawn line stops at about f = 0,4·10¹⁴ Hz, U = 0,11 V, so it never reaches the axis. — say it points toward a crossing slightly below zero, or extend the dash to f = 0.

## Checked
- One script recomputed every number from the task data with my own formulas: kertaus f = 4,759/6,379·10¹⁴ Hz; koe 1 currents 17,78/13,89/11,12/0,109/0,0002/0 mA; koe 2 curve (1,80 V 0,188 mA, 2,00 V 6,73 mA, 2,40 V 28,89 mA); the extrapolated U_k is 1,879 V, both from the fit and from two points; the six-LED fit gives k = 4,054·10⁻¹⁵ V s, b = −0,050 V, h = 6,494·10⁻³⁴ J s (−2,0 %); the k·c mistake gives 1,215·10⁻⁶ V m; worked example 6,515·10⁻³⁴ J s (−1,7 %); siirto 953,8 nm and its two mistake values; tarkistus-2 6,675·10⁻³⁴ J s (+0,7 %); exit ticket 3,06 V; the three pysähdy answers (1,4; 2,5 V; 6,7·10⁻³⁴ J s). All agree with the lesson and lesson-answers.py.
- The worked example is solved symbolically first, its units are right, its three significant figures are justified and its rough estimate is a real check.
- Figures: iu crossings at 1,88/2,30/2,52 V with slope about 1/18 Ω; sovitus points, slope triangle (≈ 4,03·10⁻¹⁵) and intercept match the data; spektrit LED peak at 629 nm with FWHM ≈ 20 nm and laser at 649 nm (marked not to scale); the ryhma grid figure carries the line through (4,6; 1,80) and (7,0; 2,80).
- Sim: sim.js implements the stated softplus model; the voltmeter is across the LED, the ammeter and resistor are in series, and the diode points forward. The 30 mA warning works, and its limits (straight above U_k, real curve curved, temperature) are stated in the model box.
- Experiments: koe-1 locks U = 2,20 V and varies λ; koe-2 locks λ = 630 and varies U. simState gives lambda, U and I at those values.
- Predictions: exactly one correct option in each; every distractor's feedback is right and uses the model values.
- Causality: the energy-gap mechanism, why extra voltage gives brightness and not colour, and heat worded per the guardrail ("sisäenergiaksi, joka siirtyy lämpönä").
- Scope: E = hf, the eV conversion shown and the Planck fit are within the FY8 täsmennys. Simulated data carry a source and are called model values.
