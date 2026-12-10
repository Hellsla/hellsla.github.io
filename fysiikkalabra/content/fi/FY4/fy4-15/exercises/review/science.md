VERDICT: FAIL
CONTENT-HASH: 827c9f3155771247

## Blocking
- content/fi/FY4/fy4-15/exercises/solutions.md:296 (L2-11 Järkevyys) — A, wrong value and internal inconsistency: "sen hyötysuhde on parhaimmillaankin noin $0{,}4$". The lesson's own worked example has a turbine converting $45\,\%$ of the undisturbed wind's power. Modern turbines reach about $0{,}45\ldots0{,}5$, and the theoretical upper limit is about $0{,}59$. So "at best about 0,4" is wrong. — Fix: "sen hyötysuhde on tavallisesti noin $0{,}4\ldots0{,}5$" (optionally: "eikä voi ylittää noin $0{,}59$:ää").

## Polish
- exercises.json:308 and the last reason (L2-11, option $10^{2}\,\text{W}$) — "teho otetaan kineettisenä energiana". Use the glossary term *liike-energia*. The physics of the feedback is right: $\tfrac12\rho A v^2 \approx 125$ has the unit N, and the mass flow is $\rho A v$.
- solutions.md (L2-11) — the lesson calls the undisturbed wind's power $P_\text{tuuli}$ and the electric power $P$. Writing $P_\text{tuuli} = \tfrac12\rho A v^3$ would keep the two apart.

## Checked
- Only L2-11 was added (exercises.json, solutions.md, answers.py lines).
- Recomputed: $v = 13{,}89\,\text{m/s}$ and $P = \tfrac12 \cdot 1{,}29 \cdot 1 \cdot 13{,}89^3 = 1{,}73\cdot10^{3}\,\text{W}$ → $10^{3}\,\text{W}$. R1 holds (mantissa $1{,}73$). R2 holds: $45\ldots55\,\text{km/h}$ gives $1{,}26\ldots2{,}30\cdot10^{3}\,\text{W}$.
- Wrong options: $\tfrac12\rho A v = 8{,}96$ → $10^{1}$; $\tfrac12\rho A v^2 = 124$ → $10^{2}$; km/h unconverted gives $8{,}06\cdot10^{4}$ → $10^{5}$. All match their options and are clear of the boundary. $3{,}6^3 = 46{,}7 \approx 47$ is right, and so is "kaksinkertainen nopeus, kahdeksankertainen teho".
- The model is the lesson's $P_\text{tuuli} = \tfrac12\rho A v^3$ (flow perpendicular through $A$, stated). $\rho = 1{,}29\,\text{kg/m}^3$ is MAFY's, and the gap to the lesson's $1{,}25$ is a P9 difference.
- Reasons: exactly one is correct, and the others' feedback is right. The mental estimate $1{,}8\cdot10^{3}$ is consistent.
- Hash 827c9f3155771247 at start and end.
