VERDICT: PASS
CONTENT-HASH: 392b6ac246cda6d4

## Blocking

## Polish
- solutions.md (L3-04, Kaava): the row $R = 0{,}040\,\tfrac{\Omega}{\text{km}} \cdot s$ is still missing, though Sijoitus a) uses it (carried).

## Checked
- Scope: the diff only, judged with the task texts it belongs to.
- All 18 common-mistake values recomputed from the task texts with my own formulas: each is the result of the error its feedback names, and none lies within 5 % of the right answer.
- L2-01: $3\,025\,000\,\text{kW}$ is $U^2 : R$ with the transmission voltage, as the feedback says. L2-10: $39{,}67\,\text{MW}$ comes from $I = P : U$ without $\sqrt{3}$, $4{,}408\,\text{MW}$ from one conductor.
- L1-07: the loss is proportional to $1 : U^2$ at constant power, so the feedback on $420$ and $3360\,\text{kW}$ is right.
- L3-04: $2{,}172$ (A) and $0{,}657$ (B) million € are the two loss values; their difference is $1{,}515$.
- L2-04: tolerance $5\,\%$ suits values read off a curve ($20\,\text{W}$, $5{,}0\,\text{A}$, $0{,}80\,\Omega$).
- L2-09: "Siirtojohdon malli" is right for a $200\,\text{MW}$ line; "pienoismalli" was not. Data and answer unchanged.
- answers.py runs. Hash the same at the start and the end.
