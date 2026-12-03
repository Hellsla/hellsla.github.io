VERDICT: PASS
CONTENT-HASH: 21cde8b6d09c395a

## Blocking

## Polish
- lesson.md:172 (pysahdy) — "kuormituksen $x$" still names a quantity with no unit and no definition. The answer (interpolation at 6, extrapolation at 30) does not depend on it — use a familiar quantity with a unit (e.g. "virran $I$ arvoilla $2\ldots10\,\text{mA}$"), or drop "kuormituksen".

## Checked
- Delta only. Hash 21cde8b6d09c395a (`--lang fi-easy`) at the start and the end.
- My previous Blocking item is resolved. The johtopaatos prompt now asks "Sopiiko suora kokeen 3 pisteisiin? Mistä sen huomasit?", so the Koe 3 criterion asks only what the prompt asks.
- My previous Polish item on "kumosivat toisensa" is resolved: the text now says "suunnilleen". In Koe 1 the residual sum at the minimum is $+0{,}11\,\text{m}$, so it is approximate there and exact in Koe 2.
- Recomputed from the sim.js data, Koe 1 ($b = 0$, step 0,01): $k = 0{,}49$ and $d = 0{,}119\,\text{m}$. Also $d(0{,}30) = 0{,}758$ and $d(0{,}60) = 0{,}436$. The residuals are 3 above and 3 below the line. This matches the model answer and criterion 4.
- Koe 2 ($k = 0{,}80$): $d(b{=}0) = 61{,}3\,\text{g}$. The best $b = 61{,}5\,\text{g}$ gives $d = 1{,}23\,\text{g}$. Residuals alternate, 3 above and 3 below.
- Koe 3 ($b = 80$ locked): the best $k = -1{,}90$ gives $d = 5{,}80\,{}^\circ\text{C}$. Residuals: $+10{,}0/-0{,}9/-5{,}7/-6{,}2/-3{,}7/+0{,}9/+7{,}0$. The ends are above the line and the middle below, as the model answer says ("noin $5{,}8$", systematic pattern, so the linear model does not fit).
- calc box: "(neliöllinen)" matches the RMS formula and `rms()` in sim.js. The least-squares $k = S_{xy}/S_{xx}$, $b = \bar{y} - k\bar{x}$ matches `fit()`.
- tarkistus-3: "virhe" → "epävarmuus" in a criterion and in the model answer is correct under the guardrails. The claim that ten times $\Delta x$ gives a tenth of the relative uncertainty holds when the reading uncertainty is fixed.
- Theory split: the same claims, with interpolation, extrapolation ("vain arvio") and the systematic-curvature condition intact. "kvantitatiivinen eli lukuarvoja antava", "origo eli $(0;\ 0)$" and "systemaattisesti eli aina samalla tavalla" are correct.
- Worked example: the added "silmämääräisesti … suunnilleen yhtä monta" is true for $T = 8{,}0t + 20$. Its residuals are $+0{,}8/-0{,}1/+0{,}5/-0{,}2/+0{,}4/-0{,}4$, which is 3 above and 3 below.
