VERDICT: PASS
CONTENT-HASH: c9585195d61ae4a7

## Blocking

## Polish
- solutions.md L1-11 Järkevyys — "noin $90\,\text{kJ}$" for $0{,}25\,\text{kg}$ water from room temperature to boiling: $4190 \cdot 0{,}25 \cdot 80\,\text{J} \approx 84\,\text{kJ}$ (from 20 °C), so "noin $80$–$90\,\text{kJ}$" is closer; the check also quotes a heat value the FY2 student cannot compute ($Q = cm\Delta T$ is FY3), so it works only as a stated fact. The conclusion (order $100\,\text{kJ}$) is right (C).
- solutions.md:235 (L3-05 Kaava) — symbol $H$ for fat's energy per kilogram is still the fuel heating-value symbol; write $E_\text{kg}$ or name $H$ as energy per kilogram (C, carried from the previous report).
- solutions.md L1-10 — the thermochemical kilocalorie (4,184 J) note from earlier is still open (0,07 %, C).

## Checked
- Hash c9585195d61ae4a7 at the start and the end; the diff touches exercises.json (L3-05 text) and solutions.md (L3-01, L3-04, L1-11 Järkevyys); no answer, unit, tolerance or answers.py line changed.
- L3-05 text: "kilossa puhdasta rasvaa … $37\,\text{MJ}$" now matches the value (pure fat ≈ 37–39 MJ/kg; body fat tissue would be lower), and the solution's $m = 30 \cdot 1{,}10\,\text{MJ} : 37\,\text{MJ/kg} = 0{,}89\,\text{kg}$ is unchanged and recomputed (0,892).
- L3-01 Järkevyys: the added caveat (six units suffice only on average; peak demand and maintenance outages need more) is correct and removes an implicit missing condition (B fixed).
- L3-04: "lukuarvoja ei voi verrata ennen yksiköiden muuntamista" is correct and agrees with the Vastaus and the lesson's rule that energies are compared in one unit.
- L1-11 Järkevyys: replacing the kettle-time check with a water-heating estimate keeps the same order of magnitude ($10^5\,\text{J}$); no contradiction with the figure (two decades right of 1 kJ).
