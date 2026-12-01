VERDICT: FAIL
CONTENT-HASH: 881bdfb1ccc5f092

## Blocking
- inquiry.json:242, 249 — (A, assessment) johtopaatos has a new criterion: "Kokeen 3 osalta totesin, että suora ei sovi …". But the prompt asks only how the best line was found and what $k$ and $b$ tell about the cart and the measuring glass. It never asks whether the line fits in Koe 3 (the coffee data). A student who answers the prompt fully fails a criterion for something the task did not ask. Fix: add one question to the prompt, e.g. "Sopiko suora kokeen 3 aineistoon, ja mistä sen näit?"

## Polish
- lesson.md:243 — "kuormituksen $x$" names a quantity that has no unit and is not defined. The answer does not depend on it, but $x$ is still a bare number. Fix: use a familiar quantity with a unit, e.g. "virran $I$ arvoilla $2\ldots10\,\text{mA}$", or drop "kuormituksen".
- inquiry.json:243 model — "poikkeamat kumosivat toisensa" holds exactly only in Koe 2 (where $b$ is free, the residuals sum to zero). In Koe 1, with $b = 0$ locked, the residual sum at the minimum is $+0{,}11\,\text{m}$, so the claim is only roughly true. Fix (optional): "suunnilleen kumosivat".

## Checked
- Diff only. Hash 881bdfb1ccc5f092 at the start and the end.
- Recomputed from the sim.js data, Koe 1 ($b = 0$, step 0,01): $k = 0{,}49$, $d = 0{,}119\,\text{m}$. Also $d(0{,}30) = 0{,}758$ and $d(0{,}60) = 0{,}436$. Residuals +/−/+/+/−/−, which is 3 above and 3 below.
- Koe 2 ($k = 0{,}80$): $d(b{=}0) = 61{,}35\,\text{g}$, best $b = 61{,}5\,\text{g}$ with $d = 1{,}23\,\text{g}$. Residuals alternate, 3 above and 3 below.
- Koe 3 ($b = 80$ locked): best $k = -1{,}90$, $d = 5{,}80\,{}^\circ\text{C}$. Residuals $+10{,}0/-0{,}9/-5{,}7/-6{,}2/-3{,}7/+0{,}9/+7{,}0$, so the ends are above and the middle below, as the new model answer says. The free least-squares fit gives the same pattern, with $d = 5{,}79$.
- johtopaatos is `after` koe-1, koe-2 and koe-3, and koe-3 is not optional. So citing Koe 3 in the model answer is legitimate. Only the prompt lacks the question.
- Worked example: the line $T = 8{,}0t + 20$ has residuals $+0{,}8/-0{,}1/+0{,}5/-0{,}2/+0{,}4/-0{,}4$. That is 3 above and 3 below, so the added sentence is true.
- calc box: "(neliöllinen)" matches the RMS formula and the sim code. This resolves my earlier Polish item.
- tarkistus-3 criteria and model answer: "virhe" → "epävarmuus" is correct under the guardrails (reading uncertainty and relative uncertainty of $k$). No numbers changed.
- Theory paragraph split: the same claims, with interpolation, extrapolation and the systematic-curvature condition intact. "kvantitatiivinen eli lukuarvoja antava" and "origo eli $(0;\ 0)$" are correct.
- pysahdy: interpolation at $x = 6$ inside $2\ldots10$ vs extrapolation at 30 is still correct.
