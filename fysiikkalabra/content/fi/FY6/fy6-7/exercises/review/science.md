VERDICT: FAIL
CONTENT-HASH: d507600aa4b60804

## Blocking
- exercises.json:374 — **A**. The feedback of choice $10^{4}\,\text{J}$ says that $7200\,\text{s}$ instead of $2\,\text{s}$ makes the result "lähes kolme kertaluokkaa suuremman". The factor is $3600 = 10^{3{,}56}$, which is more than three orders of magnitude, and the choices differ by four decades. — Fix: "…ja se tekee tuloksesta $3600$-kertaisen, yli kolme kertaluokkaa suuremman."
- exercises.json:363 / solutions.md:304 — **B**. The model assumption "Kiuas ottaa koko ajan nimellistehonsa" appears only in the solution. A sauna heater is thermostat-controlled, and this same set teaches thermostat duty (L1 floor heating, "Termostaatti pitää lämmityksen päällä keskimäärin …"). A defensible reading of "päällä noin kaksi tuntia" with a duty of 50–60 % and $1{,}5\,\text{h}$ gives $2{,}2\ldots2{,}6\cdot10^{7}\,\text{J}$, which is $10^{7}$. That breaks R2 and the guardrail "state the model's assumptions in the task". — Fix: state full power in the task text, e.g. "…ja kiuas lämmittää täydellä teholla noin kaksi tuntia".

## Polish
- solutions.md (L2-10 Järkevyys) — "sauna kuluttaa saman verran kuin noin 150 auton liike-energia" is right ($5{,}76\cdot10^{7} : 3{,}86\cdot10^{5} = 149$). "Kuluttaa" could be "käyttää" (energy is transferred, not consumed). This is style.

## Checked
- Delta only: fy6-7-L2-10 (choices, reasons, solution, answers.py lines).
- Law: $E = Pt$ with $1\,\text{kWh} = 3{,}6\cdot10^{6}\,\text{J}$ (MAFY unit conversions).
- I recomputed it: $8000\,\text{W}\cdot7200\,\text{s} = 5{,}76\cdot10^{7}\,\text{J}$, decade 8. R1: the mantissa 5,76. R2 over the stated time 1,5…2,5 h: $4{,}3\ldots7{,}2\cdot10^{7}\,\text{J}$, all $10^{8}$ (only at full power; see Blocking).
- Wrong choices: 2 s gives $1{,}6\cdot10^{4}$ (decade 4), 120 s gives $9{,}6\cdot10^{5}$ (6), $8\cdot10^{6}\,\text{W}$ gives $5{,}76\cdot10^{10}$ (11). The values and decades are right; only the "lähes kolme kertaluokkaa" phrase is wrong.
- Reasons: exactly one is correct, and the wrong ones' feedback is right (16 kWh is not 16 J; power is J/s; 2 s gives $1{,}6\cdot10^{4}\,\text{J}$).
- Car kinetic energy: $\tfrac12\cdot1000\cdot27{,}8^2 = 3{,}86\cdot10^{5}\,\text{J}$, which is right.
- Hash read at the start and at the end: the same.
