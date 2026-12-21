VERDICT: FAIL
CONTENT-HASH: 594f43b38c0033c7

## Blocking
1. **A, k6 d Kaava (solutions.md): inverted step.** From $\dot{H} = \tfrac{\dot{H}_0}{9} e^{-\mu d}$ it follows that $e^{-\mu d} = \tfrac{\dot{H}}{\dot{H}_0/9}$. The text has the reciprocal ($35{,}6$, impossible for $e^{-\mu d} \le 1$). The last line is right. Fix: replace `e^{-\mu d} &= \dfrac{\dot{H}_0 / 9}{\dot{H}}` with `e^{\mu d} &= \dfrac{\dot{H}_0 / 9}{\dot{H}}`. The Finnish original and the English version have the same error.
2. **A, k6 d answer: $31\,\text{mm}$ breaks the limit.** The thickness needed is $31{,}4\,\text{mm}$; at $31\,\text{mm}$ the yearly dose is $1{,}05\,\text{mSv}$, over $1\,\text{mSv}$. A minimum is rounded up (guardrails, P7). Fix:
   - Sijoitus: `\approx 31{,}4\,\text{mm}`.
   - Vastaus: "Tarvitaan vähintään noin $32\,\text{mm}$ paksu lyijylevy. Tulos pyöristetään ylöspäin, jotta annosraja ei ylity."
   - Rubric d: $d \approx 32\,\text{mm}$ (accept $31\,\text{mm}$ as a calculated value).
   - Part e, solution and rubric: "Tulos $32\,\text{mm}$".
   - Järkevyys may stay; $29$–$33\,\text{mm}$ may stay as reading variation. The Finnish original has the same rounding.
3. **B, k2 d Periaate: condition lost in simplification.** "Systemaattinen virhe vaikuttaa kaikkiin mittauksiin yhtä paljon" is not true in general, and the Mallivastaus contradicts it (the deviation varies with colour and changes the slope). The Finnish has a restrictive clause. Fix: "Jos systemaattinen virhe vaikuttaa kaikkiin mittauksiin yhtä paljon, se siirtää suoraa mutta ei muuta sen kulmakerrointa."

## Polish
- k5 b Vastaus: "vain, kun fotonin energia on vähintään $10{,}2\,\text{eV}$" is not an error: it is a true necessary condition, and Periaate and the rubric state the exact match. It can be misread as "any energy above $10{,}2\,\text{eV}$". Suggested: "Perustilassa oleva vety absorboi vain fotoneja, joiden energia vastaa siirtymää ylemmälle tasolle. Pienin tällainen energia on $10{,}2\,\text{eV}$." Same in the Finnish.

## Checked
- Hash 594f43b38c0033c7 at start and end; briefly 9301c968666d2648 mid-review (solutions.md rewritten by another process, then back).
- Script comparison with the Finnish: same structure, points, tolerances, correct options and every LaTeX expression in tasks and solutions; the model figures differ only in alt texts and one label.
- k2–k7 recomputed in one own script, k1 by hand: $h = 6{,}81 \cdot 10^{-34}\,\text{J}\,\text{s}$ (range $6{,}18$–$7{,}37$); $T_{1/2} = 3{,}18\,\text{min}$, $N(15) = 30{,}5$; $28{,}30$ and $17{,}59\,\text{MeV}$, $3{,}37 \cdot 10^{14}\,\text{J/kg}$; $656{,}5$ and $121{,}6\,\text{nm}$, $2{,}80\,\text{eV}$; $\mu = 0{,}1137\,\text{mm}^{-1}$, $3{,}9\,\%$; $0{,}321$, $1540\,\text{MBq}$, $511\,\text{keV}$, $2{,}43\,\text{pm}$, $5{,}32\,\text{mSv}$, $2{,}7\,\text{TBq}$. All agree with answers.py.
- Each k1 item has exactly one correct option. Added word explanations, scope and other rubrics are right.
