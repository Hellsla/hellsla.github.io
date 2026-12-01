VERDICT: FAIL
CONTENT-HASH: 763ab4659971eb79

Audit (science, full), 2026-11-30. Not a gate report; science.md is untouched.

## Blocking
- **Major (consistency with the theory, significant figures)** solutions.md:11 (fy1-2-L1-02), Vastaus. The solution says: "Loppunolliin päättyvänä kokonaislukuna annettu $384\,400\,\text{km}$ on tämän kirjan tehtävissä tarkka arvo". The Moon's mean distance is a measured value, not an exact one. The lesson says that its trailing zeros are ambiguous and that a measured value's zeros are significant; neither statement makes it exact. The answer 384,4 Mm is right, but the stated reason teaches a third rule. Fix: "Muunnoskerroin $1\,\text{km} = 10^{-3}\,\text{Mm}$ on tarkka, joten muunnos ei muuta tarkkuutta: lukuarvo jaetaan tuhannella eikä tulosta pyöristetä."

## Polish
- **Minor (source not verifiable here)** solutions.md fy1-2-L2-08, Annettu: "mediaaniltaan noin $25\,\mu\text{g}$" (1989–1991). I could not check this against the cited BIPM page offline. Fix: confirm the number and its wording on the BIPM *History of the SI: kilogram* page, or quote that page's own figure.

## Checked
- One script recomputes all 20 answers: 0,082 mm; 384,4 Mm; 1,7 m²; 116 mm; 400,7 px; 5,0 m/s; 1,28 s; 1,6·10⁷; 500; 240 ha; 1,3255 milj. km; 19,5 m/s (the ship; the train 18,3 m/s); 0,1549 kg; 1,0 min; 10⁻⁴ % (40 times 2,5·10⁻⁶ %); 63 250 AU; 674,4; 40,2 h; 2,00 s; 1,54 h → 1,5 h (A lasts longer). Every value matches answers.py and exercises.json.
- The dimensional analysis in L3-04 is right (c = 0, b = −½, a = ½). The small-swing condition is stated, and the role of k and 2π is explained correctly.
- L2-07: the unit check (l²/s) correctly exposes the wrong formula. L2-06: the kg header error and the mean are right.
- L1-06, L1-08 and L1-09 each have one correct option. Every feedback is right: newton is derived, the litre is not SI, km/h² is not a speed.
- The kilogram definition (fixed h, with the metre and the second) and the reason for leaving the artefact are correct. Part d separates definition from measurement uncertainty.
- Rounding reasons name the really limiting datum. Exact factors (1,852, 1920 px, 86 400 s) are treated as exact.
- Figure ruler-read: the rod's ends are at 2,0 cm and 13,6 cm, as the solution reads them.

## Scores
- 1 Physics and mathematical correctness: **3**. Every number and model is right. One solution states a significant-figure rule that conflicts with the theory.
- 6 Experimental reasoning and data analysis: **4**. Data tasks are interpreted (unit error, unit comparison, BIPM source), and part d treats measurement uncertainty. No task estimates an uncertainty.
