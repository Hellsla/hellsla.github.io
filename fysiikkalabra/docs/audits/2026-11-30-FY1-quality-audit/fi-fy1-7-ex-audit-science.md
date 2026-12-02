VERDICT: PASS
CONTENT-HASH: 6f84f2c00e8197fd

Quality audit (science, full), exercise set of fy1-7, 2026-11-30. Counts: Critical 0, Major 0, Minor 5.

## Blocking
(none)

## Polish
- **Minor (rounding reason)** solutions.md fy1-7-L2-03: "kaksi merkitsevää numeroa, koska tilavuus $10\,\text{ml}$ luetaan asteikolta noin $1\,\text{ml}$:n tarkkuudella". The volume is a difference of two readings, each about ±1 ml (half of a 2 ml division), so it is about $(10 \pm 2)\,\text{ml}$ (L2-07's own solution reasons this way). Fix: "lukemien erotus on noin $(10 \pm 2)\,\text{ml}$, joten tuloksessa on korkeintaan kaksi merkitsevää numeroa".
- **Minor (B, unstated assumption)** solutions.md fy1-7-L3-05: "Tilavuus $100\,\text{cm}^3$ ja massa $520\,\text{g}$ ovat tarkkoja arvoja". The task does not say so, and the answer is very sensitive to m: 515 g gives 39,1 cm³ and 525 g gives 40,7 cm³. Fix: say in the task that the values are exact, or round to $40\,\text{cm}^3$ with that reason (tolerance 0,03 already accepts 40).
- **Minor (magnitude wording)** solutions.md fy1-7-L2-09 d): "Saturnus on Neptunusta suurempi mutta vain noin puolet sen tiheydestä". 687/1638 = 0,42. Fix: "alle puolet" or "noin 40 %".
- **Minor (terms, guardrails)** solutions.md fy1-7-L2-07: "jos kummankin lukeman **virhe** on $1\,\text{ml}$, tilavuus on $12 \pm 2\,\text{ml}$". The ± interval is an uncertainty, not an error. Fix: "jos kummankin lukeman epävarmuus on noin $1\,\text{ml}$, tilavuus on $(12 \pm 2)\,\text{ml}$ ja tiheys todennäköisesti noin …".
- **Minor (answers.py model)** answers.py fy1-7-L2-05 uses `fit()` with a free intercept (2,706), while the task asks for a line "origon kautta". The through-origin slope is 2,705, so the rounded answer is unchanged. Fix: compute $\sum Vm/\sum V^2$ for the task's own model.

## Checked
- One script recomputed all 25 answers with my own formulas, all agreeing with answers.py:
  - L1-01 11,33; L1-02 94,5; L1-03 400; L1-04 1800; L1-05 920; L1-08 56,5; L1-09 0,448
  - L2-01 1,93; L2-02 1,975; L2-03 8900; L2-04 788 (1648 if the flask is forgotten); L2-05 2,706 (2,705 through the origin)
  - L2-06 slope 0,9205 and intercept 84,97 g; L2-07 8,92 (range 7,64–10,7); L2-08 0,90 < 1,2 < 2,7 < 9,0
  - L3-01 3,32; L3-02 4,42; L3-03 71,05 m; L3-04 11,3, 9,42 and −16,7 %; L3-05 39,94 cm³ (Cu 357,8 g, Al 162,2 g)
- L2-09:
  - $6m/(\pi d^3)$ gives 5493 kg/m³ for Earth and 619 kg/m³ for Saturn, 0,38 % and 9,8 % under NASA's values.
  - The oblateness explanation is quantitatively right: $1-f$ is 0,9966 for Earth and 0,902 for Saturn, and 619/0,902 = 686.
  - Planet table values agree with NASA's fact sheet.
- L2-10: the PhET readings give 2,698–2,703 kg/l, and the prediction is 25,0 kg.
- Figures: cylinders-read is drawn at 40 ml and 50 ml on a 2 ml scale, with numbers every 20 ml, as the solution reads it. The gold bar carries the task's three edges, and the sinker no numbers. No figure gives the answer away.
- Conditions stated: the volume additivity assumption is in L3-02 and L3-05; L2-06 explains the intercept by the empty glass.
- Choice tasks L1-06 and L1-07 each have exactly one correct option, and every distractor's feedback gives the right reason. L2-08's ordering is right.
- All solutions solve symbolically first, show the conversions and run a real reasonableness check. Rounding is justified except in the items above.

## Scores
- Dimension 1 (physics and maths correctness): **4**. Every answer, figure and model is right; only minor rounding justifications and wording are imprecise.
- Dimension 6 (experimental reasoning, science side): **4**. Fitted data with an intercept, displacement errors and a sourced NASA dataset are interpreted and model limits explained; uncertainty is quantified once (L2-07) and stated loosely elsewhere.
