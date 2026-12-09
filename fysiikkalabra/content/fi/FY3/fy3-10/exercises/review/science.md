VERDICT: PASS
CONTENT-HASH: 0e99e49869798e65

## Blocking

## Polish
- exercises.json:384 (fy3-10-L2-10, first reason's feedback) — "$n = 41\,\text{mol}$" is dimensionally wrong: $p/(RT) = 41\,\text{mol/m}^3$ is an amount per volume, not an amount — write "saataisiin $41\,\text{mol/m}^3$, joka ei ole ainemäärä". The point of the feedback (the volume belongs in the equation) is right.
- exercises.json (fy3-10-L2-10, text) — the question asks to estimate $n$, but the word "suuruusluokka" appears only in the definition that follows — ask "Arvioi päässä ilman ainemäärän $n$ suuruusluokka …".

## Checked
- Diff: the two `bar` edits (oxygen-bottle task and fy3-10-L3-03) only move "= 100 kPa" into one LaTeX span. No number or physics changed.
- New fy3-10-L2-10: $n = pV/(RT)$ from $pV = nRT$ is solved symbolically, with $T$ in kelvins and $p$ in pascals. Air as an ideal gas is stated in the Periaate. The task is within FY3.
- Recomputed: $10^{5}\cdot168/(8{,}31\cdot293{,}15) = 6{,}90\cdot10^{3}\,\text{mol}$, so the order of magnitude is $10^{4}\,\text{mol}$. The extremes $105\,\text{m}^3$ at 298 K and $240\,\text{m}^3$ at 288 K give $4{,}24\cdot10^{3}$ and $1{,}00\cdot10^{4}\,\text{mol}$, the same decade.
- Distractors recomputed, each really wrong and its feedback right:
  - floor area: $2{,}3\cdot10^{3}$
  - $T = 20$: $1{,}01\cdot10^{5}$
  - $R = 0{,}0831$ with SI units: $6{,}9\cdot10^{5}$
  - $293/20 = 14{,}6$
  - Exactly one option and one reason are correct.
- The head estimate $10^{7}/(2{,}4\cdot10^{3}) \approx 4\cdot10^{3}$ is right.
- The mass check agrees: $6{,}9\cdot10^{3}\,\text{mol}\cdot29\,\text{g/mol} = 200\,\text{kg}$ and $1{,}2\,\text{kg/m}^3\cdot168\,\text{m}^3 = 202\,\text{kg}$.
- answers.py: the new lines use the file's own `R` and `K()`, and the asserts match my own decade function.
- The hash was the same at the start and the end.
