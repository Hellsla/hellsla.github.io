VERDICT: PASS
CONTENT-HASH: 3e9176d500581fb6

## Blocking

## Polish
- lesson.md:241 (pysahdy) — "kuormituksen $x$" leaves the physical quantity on the horizontal axis vague. The physics is right, and the diff did not touch this. Optional: name a concrete quantity.
- My earlier koe-3 feedback polish item still applies to text this diff did not touch.

## Checked
- inquiry.json explain model answer: "poikkeamat kumosivat suunnilleen toisensa" now holds for both koe-1 and koe-2. In koe-1, with $b$ locked at 0 and $k = 0{,}49$, the deviations sum to $+0{,}11\,\text{m}$. In koe-2, at the smallest $d$, the mean deviation is about zero. This resolves my earlier polish item.
- inquiry.json explain prompt: the new question ("Sopiko suora kokeen 3 aineistoon, ja mistä sen näit?") is already answered in the unchanged model answer:
  - the smallest $d$ is about $5{,}8\,{}^\circ\text{C}$ (I recomputed $5{,}80$ at $k = -1{,}90$ earlier);
  - the residuals are above the line at the ends and below it in the middle, so the dependence is curved;
  - the `after` list includes koe-3.
- No other number, symbol or unit changed. The koe-1 and koe-2 values ($0{,}12$, $0{,}76$, $0{,}44\,\text{m}$; $61\,\text{g}$, $1\,\text{g}$ at $b \approx 61\,\text{g}$) are the ones I verified before.
- The content hash was the same at the start and the end.
