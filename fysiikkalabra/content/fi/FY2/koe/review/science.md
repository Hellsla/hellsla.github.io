VERDICT: FAIL
CONTENT-HASH: e91e7cc2b3f36775

## Blocking
- [A] fy2-k5 a), precision of the answer and its rubric. The new Vastaus gives $175\,\text{GWh}$ "kolmeen merkitsevään numeroon, sillä vuoden pituus on tarkka". The year is exact, but the power $20\,\text{MW}$ also limits the answer. By the house rule (a rated value's trailing zeros are significant, 480 kW has three) it has two figures, so the answer is $1{,}8 \cdot 10^{2}\,\text{GWh}$. The rounding reason is therefore wrong. The rubric's `units_precision` (2 p) now asks for "noin $175\,\text{GWh} = 1{,}75 \cdot 10^{2}\,\text{GWh}$", so a student who rounds correctly to $180\,\text{GWh}$ loses points. $180$ is also $2{,}7\,\%$ from $175{,}2$, outside the $0{,}02$ tolerance. k5 c) still rounds to two figures ($8200$), so the task is not consistent with itself. Fix it one of two ways:
  - give the data as $20{,}0\,\text{MW}$;
  - restore $180\,\text{GWh}$ (two figures, as the power), continue with the computed value, and accept both in the rubric.

## Polish
- [Minor] fy2-k3 c) Kaava derives $m = e\,E_\text{hyöty}/\eta$, but Sijoitus substitutes into $m = e\,E_\text{pa}$ with $E_\text{pa}$ computed beforehand. The house rule says to substitute into the last symbolic form. Annettu also lists the derived fuel energies as given data.
- [Minor] fy2-k3 c) Vastaus: "kaksi merkitsevää numeroa kuten päästökertoimissa". $112$ has three figures and $74$ has two, so the reason should name the factor of $74$ (or the "noin"). The result itself is fine.
- [Minor] fy2-k4: a uniform $\pm 20\,\text{kWh}$ on December's $15\,\text{kWh}$ allows a negative value. This is harmless for e), which uses only June, July and September.
- Carried from the previous report: in fy2-k7 c) the `math` criterion says $400\,\text{Wh}$, which Sijoitus no longer shows. In fy2-k2 a) the Kaava row has a number in it.

## Checked
- Round 1, after corrections. I read the diff since 10b5ba77e6 (tasks.json, solutions.md, answers.py) and recomputed every new or changed number with my own formulas:
  - k3 c): $E_\text{pa} = 18\,000\,\text{kWh}/\eta \cdot 3{,}6\,\text{MJ/kWh}$ gives $76\,235$ and $72\,000\,\text{MJ}$. The emissions are $8538$ and $5328\,\text{kg}$ (answers.py agrees). Ratio $1{,}60$, which is $1{,}51$ (factors) times $1{,}06$ (efficiencies), as the Järkevyys says.
  - IPCC defaults, wood $112\,\text{g/MJ}$ and gas oil $74\,\text{g/MJ}$: correct. The emission is computed from the fuel energy, not the delivered heat: correct.
  - k4 e): the differences are $20$ and $440\,\text{kWh}$, against a worst-case uncertainty of $40\,\text{kWh}$ for a difference ($11\times$). The conclusions are correct and the criteria match the solution.
  - k5 a): $175{,}2\,\text{GWh}$, then $122{,}6\,\text{GWh}$ and $8176$ homes. The arithmetic is right; only the precision is wrong (see Blocking).
- k3 d) reasoning (origin of the carbon, regrowth, time horizon) is right and makes no claim of carbon neutrality. The Hyväksytään myös note now points to d).
- The k6 d) rewording is fine: the data under the table give both annual energies.
- Points: k3 5+3+3+4, k4 3+3+3+3+3, k5 4+4+4+3, each 15. The criteria sum to each part's points. Everything stays in FY2 scope.
- The hash was the same at the start and at the end.
