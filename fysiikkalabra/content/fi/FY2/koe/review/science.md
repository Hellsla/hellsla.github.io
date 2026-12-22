VERDICT: PASS
CONTENT-HASH: e2e6029bdf0523d7

## Blocking

## Polish
- [Minor] fy2-k3 c): the `calculation` criterion still names the fuel energies "$76\,200\,\text{MJ}$ ja $72\,000\,\text{MJ}$", which the solution's Sijoitus does not show. The values are correct and both routes are valid. Carried.
- [Minor] fy2-k4: the uniform $\pm 20\,\text{kWh}$ on December's $15\,\text{kWh}$ allows a negative value. This does not matter for e). Carried.
- Carried, unchanged: in fy2-k7 c) the `math` criterion says $400\,\text{Wh}$, which Sijoitus does not show. fy2-k2 a) has a number in its Kaava row.
- [Minor] fy2-k4 e): $\Delta E$ names a difference between two months' production, while elsewhere in this course it means the energy in $P = \Delta E/\Delta t$. The meaning is clear from the line before it. Carried.

## Checked
- Round 4, delta (task 88.4b, B 535). The committed version still has the hash of my previous PASS (25c574449d0388fd). Since then only two lines differ: one in solutions.md and one in tasks.json. Both match the approved wording exactly; LaTeX, points and tags are unchanged.
- fy2-k6 d) Vastaus, "vaihtelee voimakkaasti vuorokauden aikana, kuten taulukosta näkyy": the table gives wind $5600$, $2100$ and $900\,\text{MW}$ at $3$, $9$ and $18$, which is about $62\,\%$, $23\,\%$ and $10\,\%$ of $9000\,\text{MW}$. The table supports the new claim; it did not support "lähes nollasta täyteen tehoon". It agrees with c), with the rubric ("tuuli ei tuota tasaisesti", "vaihtelevasti") and with the calm-weather conclusion.
- fy2-k6 d) numbers recomputed: $0{,}30 \cdot 9000 \cdot 8760 \to 23{,}7\,\text{TWh}$ and $0{,}90 \cdot 4400 \cdot 8760 \to 34{,}7\,\text{TWh}$. Unchanged and correct.
- fy2-k5 b) third criterion, "Osa lämmöstä karkaa ympäristöön": consistent with the task's $70\,\%$ recovery ($30\,\%$ not recovered) and with the Mallivastaus ("Osa lämmöstä karkaa ilmaan ja rakennuksiin"). c) still gives $0{,}70 \cdot 175{,}2\,\text{GWh} \approx 122{,}6\,\text{GWh}$, about $8200$ houses.
- No other mention of the old wordings remains in tasks.json or solutions.md, and nothing else contradicts the new ones.
- practice.py check: OK. The hash was e2e6029bdf0523d7 at the start and at the end.
