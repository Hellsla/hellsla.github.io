VERDICT: PASS
CONTENT-HASH: 2031f045a64861c9

## Blocking
None.

## Polish
- [Minor] fy2-s1 a) Kaava ends in $N = E/(kP_\text{n}t)$, but Sijoitus computes $E_1$ first. In b) Kaava the letter $E$ has two meanings. Both are carried from round 1 and are form only.

## Checked
- Round 2. This round checks the round-1 blocker. In fy2-s2 e), the Johtopäätös now says "ero lähteiden välillä ei muuta johtopäätöstä". The model answer now keeps two things apart: the change in the result ($33\,\text{kg}$ a year, $1{,}3\,\%$ of coal's emission) and the conclusion, which does not change. The rubric's third criterion asks for exactly this. This also matches fi and en.
- The repeated explanation is gone. *Moninkertaisesti* is now explained once.
- I recomputed every number with my own script, and all of them agree with answers.py and the text:
  - a): $E_1 = 14{,}016\,\text{GWh}$; $N = 27{,}1 \to 28$ ($27$ turbines give $378\,\text{GWh}$); the yearly emissions $311\,600$, $186\,200$ and $4180\,\text{t}$; the cuts $40\,\%$ and $99\,\%$.
  - b): $58{,}1$ and $54{,}5\,\text{MW}$; $7\,\text{MW}$ in a calm spell, so more than $73\,\text{MW}$ must come from elsewhere; the yearly means $43$ and $45\,\text{MW}$.
  - c): one solar park $9{,}6\,\text{GWh}$; $40$ parks $385\,\text{GWh}$; winter $15\,\text{GWh}$, which is $7{,}1\,\text{MW}$.
  - d): $252 + 88 + 40\,\text{GWh}$; $k = 0{,}11$; $1{,}4 \cdot 10^4\,\text{t}$, a cut of $95\,\%$; $64{,}5$ and $15{,}5\,\text{MW}$; more than $50\,\text{MW}$ without biomass; fuel ratio $\approx 1/6$; biomass share $11\,\%$.
  - Alternatives: $473\,\text{GWh}$ and $4{,}6 \cdot 10^3\,\text{t}$; $0{,}54$, $8{,}7 \cdot 10^4\,\text{t}$ and $72\,\%$; the common-mistake $43{,}8\,\text{GWh} \to 9$.
  - s2 e): $33$, $0$ and $2460\,\text{kg}$; $1{,}3\,\%$; $21\text{–}168\,\text{kg}$.
- Points: $16$ and $16$. The criteria add up in every part.
- `practice.py check` gives OK.
- Nothing else changed in the physics since round 1. The scope is still FY2's.
- The hash was $2031f045a64861c9$ at the start and at the end.
