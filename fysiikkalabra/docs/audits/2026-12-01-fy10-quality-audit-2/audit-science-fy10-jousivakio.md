VERDICT: PASS
CONTENT-HASH: 5b106266d8d24ded

# Science audit: fy10-jousivakio (Jousivakion määrittäminen), round 1, full

## Blocking
None.

## Polish
- [Minor] investigation.md lines 170–176 and 202, Laajennus. The model $T = 2\pi\sqrt{m/k}$, with "$m$ värähtelevän kappaleen massa punnustelineineen", holds only if the spring's own mass is small compared with $m$. The page states that condition only inside `::: tuki O OO`, and `templates/investigation.js` hides that block in mode I. Mode I is also the mode in which line 18 makes the extension compulsory. The oscillation figure shows a visible "vakiotermi" intercept, so an I-mode student sees an intercept that the stated model does not explain. Suggested fix: move the sentence "Jousen oma massa värähtelee osittain mukana … Kulmakerroin ei riipu siitä" outside the tuki box. Also, "Pienillä värähtelyillä" is a fair practical condition (category C). The condition that actually matters is that the spring stays taut and inside its linear range throughout the oscillation; the period does not depend on amplitude.
- [Minor] Lines 141 and 165: in $k = (k \pm \Delta k)\,\text{N/m}$ the symbol $k$ stands for both the quantity and its numerical value. A form such as $k = (\ldots \pm \ldots)\,\text{N/m}$ or $\bar{k} \pm \Delta k$ would avoid this.

## Checked
I checked investigation.md, investigation.json, teacher.md, physics-guardrails, the standard and the setup image. The content hash is unchanged from start to end. I recomputed the claims with a synthetic-data script (scratchpad `jousi.py`):
- **Equilibrium and Newton III.** $F = G = mg$, and the body pulls the spring with an equal and opposite force. In the setup image the $\overline{F}$ arrow is about 200 px and the $\overline{G}$ arrow about 206 px, i.e. equal, and there are no extra forces. $l_0$, $l$ and $x = l - l_0$ match the dimension bars.
- **Model figure.** Both corners of the $\Delta x$, $\Delta F$ triangle lie on the line (computed y 217.9 and 114.5 against the drawn 218 and 114.5), and the line passes through the origin.
- **Axis choices.**
  - $F$ against $l$: slope $k$, intercept $-kl_0$.
  - Axes swapped: slope $1/k$.
  - Preloaded close-wound spring: slope $k$, intercept $F_0 > 0$.
  - All three are correct in the text and in teacher.md.
- **Hanger.** Both consistent methods give slope 25,0 and intercept 0. The mixed method gives intercept $-m_\text{h}g$, which is the "vakiotermi" the text claims.
- **Oscillation.** $T^2 = 4\pi^2 m/k$ has slope $a = 4\pi^2/k$, and $k = 4\pi^2/a$ is recovered. With spring mass $m_\text{s}/3$ added, the slope is unchanged and the intercept is positive, matching the figure (14 px above the axis). $\Delta k/k = \Delta a/a$ is confirmed numerically (0,0200 against 0,0200). Timing ten periods divides the start and stop error by ten: correct.
- **Uncertainty and conclusions.** The half-range of the steepest and shallowest slopes is correct, and those lines are "arvioi", as the guardrail asks. Treating the fit's standard error as $\Delta k$ is acceptable at this level. The overlapping-intervals sentence follows the guardrail ("sopusoinnussa", not proven equal). The text says that both readings, $l$ and $l_0$, affect $x$.
- **Other.** Safety items are correct. No plain number with a unit appears in the prose. Every misconception in teacher.md agrees with the student page.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | Everything is correct and recomputes. One condition (spring mass) is out of view in mode I. |
| 6 Experimental reasoning, physics of models and uncertainty | 5 | Sound handling of the line through the origin, the intercept causes, the slope uncertainty and the comparison of the two methods. |
