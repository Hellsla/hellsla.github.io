VERDICT: PASS
CONTENT-HASH: 0508d90b39a449f8
SCOPE: delta added-exercise from 78866b2922922eef base 7c23a78e2fbb

## Blocking

## Polish

## Checked
- Delta only: fy6-7-L2-10 (task, choices, reasons, solution, answers.py lines).
- Previous A fixed: the $10^{4}$ feedback now says "yli kolme kertaluokkaa". This is right: $7200 : 2 = 3600 = 10^{3{,}56}$.
- Previous B fixed: the task text now says "päällä noin kaksi tuntia täydellä teholla". The solution's Oletukset says the same, so the thermostat-duty reading is gone.
- Law: $E = Pt$ with $1\,\text{kWh} = 3{,}6\cdot10^{6}\,\text{J}$ (MAFY unit conversions; the brief's form).
- Recomputed: $8000\,\text{W}\cdot7200\,\text{s} = 5{,}76\cdot10^{7}\,\text{J}$, which is $10^{8}$. R1: the mantissa 5,76 is outside 2,5…3,5. R2: $t = 1{,}5\ldots2{,}5\,\text{h}$ gives $4{,}32\ldots7{,}2\cdot10^{7}\,\text{J}$, all $10^{8}$. answers.py's asserts pass.
- Wrong choices recomputed:
  - 2 s gives $1{,}6\cdot10^{4}$ (decade 4).
  - 120 s gives $9{,}6\cdot10^{5}$ (decade 6).
  - kilo taken twice gives $5{,}76\cdot10^{10}$ (decade 11).
  - Each feedback's number and slip agree with these.
- Reasons: exactly one is correct, and each wrong one's feedback is right.
- Järkevyys: the car's $\tfrac12\cdot1000\cdot27{,}8^2 = 3{,}86\cdot10^{5}\,\text{J}$, ratio $149 \approx 150$. Both are right.
- Hash read at the start and at the end: the same.
