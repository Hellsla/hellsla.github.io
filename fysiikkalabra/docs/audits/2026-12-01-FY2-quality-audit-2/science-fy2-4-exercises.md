VERDICT: PASS
CONTENT-HASH: 47ad0bab5c624779

Audit (full) of the fy2-4 exercise set (exercises.json, solutions.md, answers.py; figure fy2-4/grid). I worked out all 21 numeric answers again with my own formulas (/tmp/claude-0/audit/recalc.py), and each falls inside its tolerance. Highlights: L1-09 78,8 % with MAFY's 40,6 MJ/kg (docs/mafy-arvot.tsv, VERIFIED); L2-06 per row 80, 78,7, 79,8 and 79,2 %, all inside ±3 % of 79,17; L3-04 53,3 kWh, ratio 3,14, useful energies 15,3 and 13,3 kWh, loss 40 kWh; L3-05 9,0 W on every row, heat share 0,694–0,704, 6,89 kWh, 1,38 € out of a total of 1,97 €.

## Blocking
(none)

## Polish
- **Minor (B, causality), solutions.md:219 (L3-04).** The solution says "Samankokoisten autojen hyötyenergiat ovat lähes yhtä suuret … koska molempien on ajettava sama matka." The task never says the cars are alike. Equal useful energy also needs similar mass, drag and speed, and covering the same distance alone does not guarantee it; the numbers themselves differ by 15 %. Fix: state in the task that the cars are similar in size and driven alike, and give the reason as "samanlaiset autot samassa ajossa tarvitsevat suunnilleen saman hyötyenergian".
- **Minor (definitions), solutions.md throughout, e.g. L1-02, L2-03, L3-05.** "muuttuu lämmöksi" / "lämmöksi muuttuva sähköenergia" is used, while the FY2 term is *lämpöenergia*. Fix: write "lämpöenergiaksi" (consistency with FY3).

## Checked
- Every line of answers.py matches the physics of its task text. The units and tolerances fit the significant figures (L3-02 2083 s: an answer of 2,1·10³ s is inside the tolerance).
- fy2-4/grid: the input arrow is 8 squares (160 units, aligned to the grid), the useful arrow 2 squares and the loss arrow 6 squares, with 240 J labelled. The description gives the same information and no output values. L2-09 gives 25 % and L3-03 gives 180 J.
- L1-06, L2-07 and L2-08 each have exactly one correct option. The distractor feedback is right, including the loss powers 0,5 kW and 100 W in L2-07.
- L2-05, L2-06 and L3-05 data are labelled "Esimerkkimittaus". The lamp efficiencies are plausible (5, 7, 20 and 30 %).
- L3-05 correctly identifies E_h/E_o as the loss share rather than the efficiency, and the 70 % is used right for the yearly heat.
- The solutions are symbolic before substitution, and the percent conversions are explicit. The rounding is justified, and the reasonableness checks are real (sums back to E_o).
- Scope: one device each. L3-04 states that production is not included, and there is no chain product.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | All answers right; one causal sentence with an unstated condition |
| 4 Exercise quality (physics) | 4 | Right models, realistic magnitudes, labelled data |
| 6 Experimental reasoning (physics) | 4 | Example data labelled, rows compared for consistency; uncertainty only qualitative |

Findings: Critical 0, Major 0, Minor 2.
