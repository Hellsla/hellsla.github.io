VERDICT: PASS
CONTENT-HASH: a9a37e8c2f306c06

## Blocking

## Polish
- [Minor] fy2-s1 a) The Kaava block ends in $N = E/(kP_\text{n}t)$, but Sijoitus computes $E_1$ first and then $N$. This is form only (substitute into the last symbolic form); the numbers are right. Carried from the previous report.
- [Minor] fy2-s1 b) Kaava: the general rows $E = Pt$, $P = E/t$ use $E$, and the last row uses $E$ for the city's annual consumption. The same letter means two things in one block. It is not wrong (category 6). Carried.

## Checked
- Round 1 of the corrected set, judged in full. The old parts a) and b) are now one part a) (4 p: number of turbines, then emissions and cuts). s2 e) is new: the household calculation with each source's figure.
- I recomputed every number in one script with my own formulas, and every value agrees with answers.py and tasks.json:
  - a): $E_1 = 14{,}016\,\text{GWh}$; $N = 27{,}11 \to 28$ ($27$ turbines give $378\,\text{GWh}$); the nominal-power mistake gives $43{,}8\,\text{GWh}$, so $9$ turbines.
  - a) emissions: $3{,}116 \cdot 10^5$, $1{,}862 \cdot 10^5$ and $4{,}18 \cdot 10^3\,\text{t}$; cuts $40{,}2\,\%$ and $98{,}7\,\%$.
  - b): $58{,}1$ and $54{,}5\,\text{MW}$; calm $7\,\text{MW}$, gap $73\,\text{MW}$; year averages $44{,}8$ and $43{,}4\,\text{MW}$.
  - c): one park $9{,}636\,\text{GWh}$; $7{,}1\,\text{MW}$ from the parks in winter.
  - d): $252{,}3 + 87{,}6 + 40{,}1\,\text{GWh}$; $k = 0{,}114$; about $1/6$ of the fuel; $14\,103\,\text{t}$; $95{,}5\,\%$; peak $64{,}5$ and $15{,}5\,\text{MW}$; $55{,}5\,\text{MW}$ without biomass; share $10{,}6\,\%$. Alternatives: $473\,\text{GWh}$, $4{,}56 \cdot 10^3\,\text{t}$, $0{,}542$, $8{,}74 \cdot 10^4\,\text{t}$, $72\,\%$.
  - s2 e): $33\,\text{kg}$, $0\,\text{kg}$, $2460\,\text{kg}$, $1{,}3\,\%$, $21\text{–}168\,\text{kg}$.
- The tolerances of merged a) accept the rounded answers: $3{,}1 \cdot 10^5$ ($0{,}5\,\%$), $1{,}9 \cdot 10^5$ ($2{,}0\,\%$ against $3\,\%$), $40$ against $40{,}2\,\%$, and $99$ against $98{,}7\,\%$.
- The significant-figure reasons are right: two, as in the emission factors and the table shares; a count of turbines is an integer rounded up.
- Points: s1 is 4+4+3+5 = 16 and s2 is 3+2+4+4+3 = 16. Every part's criteria add up to its points. The s2 e) rubric asks only for what the task gives: the formula, both results with the difference, and the comparison with the coal value or the source's range.
- The emission factors are the IPCC AR5 WGIII Annex III medians, and onshore wind's range $7\text{–}56$ is right. The biomass factor is stated as an assumption. No method is called emission-free. $11\,\text{g/kWh} = 11\,\text{t/GWh}$. Everything is FY2 scope ($P = E/t$, $m = eE$).
- The hash was the same at the start and at the end.
