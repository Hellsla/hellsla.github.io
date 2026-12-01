VERDICT: PASS
CONTENT-HASH: aa3782689af03321

## Blocking

## Polish
- inquiry.json:243 (explain model answer) — "poikkeamat kumosivat toisensa" is exact only in koe-2, where $b$ is varied: there the smallest $d$ makes the mean deviation zero. In koe-1 $b$ is locked at 0. At $k = 0{,}49$ the deviations $+0{,}11, -0{,}18, +0{,}13, +0{,}14, -0{,}05, -0{,}04$ sum to $+0{,}11\,\text{m}$, so they do not cancel exactly. Fix: "poikkeamat suunnilleen kumosivat toisensa".
- lesson.md:241 (pysahdy) — "kuormituksen $x$" leaves the physical quantity on the horizontal axis vague. The physics is right. Optional: name a concrete quantity, for example current or resistance.
- My earlier koe-3 feedback polish item still applies to text this diff did not touch.

## Checked
- I recomputed the explain model's numbers from the sim's data (DS in sim.js, RMS $d$):
  - koe-1: minimum $d = 0{,}119\,\text{m}$ at $k = 0{,}49$; $d(0{,}30) = 0{,}76\,\text{m}$; $d(0{,}60) = 0{,}44\,\text{m}$.
  - koe-2: $d(b{=}0) = 61{,}3\,\text{g}$; minimum $d = 1{,}2\,\text{g}$ at $b = 61{,}5\,\text{g}$, with 3 points above the line and 3 below.
  - koe-3: minimum $d = 5{,}80\,{}^\circ\text{C}$ at $k = -1{,}90$. The residuals $+10, -0{,}9, -5{,}7, -6{,}2, -3{,}7, +0{,}9, +7$ are above the line at the ends and below it in the middle. All of this matches the new text.
- The new koe-3 criterion (a systematic deviation pattern means the model does not fit, even at the smallest $d$) agrees with the theory, the glossary and the koe-3 question. The explain item's `after` includes koe-3.
- Worked example: I checked the new claim that the line has about as many points above it as below. Against $T = 20 + 8{,}0t$ the kettle data's residuals are $+0{,}8, -0{,}1, +0{,}5, -0{,}2, +0{,}4, -0{,}4$: 3 above and 3 below. The claim is true. The least-squares line is $7{,}85t + 20{,}5$, so the hand-drawn line is reasonable.
- The `calc` box now says "(neliöllinen)". It correctly names the RMS that sim.js computes.
- The transfer model answer now says "suhteellinen epävarmuus" instead of "virhe". That matches the guardrail terms.
- lesson.md, Lineaarinen malli: the paragraphs were split with no sentence or number changed. The interpolation and extrapolation conditions and the curvature criterion are kept.
- The content hash was the same at the start and the end.
