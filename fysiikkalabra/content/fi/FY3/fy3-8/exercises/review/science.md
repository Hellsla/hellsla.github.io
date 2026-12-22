VERDICT: PASS
CONTENT-HASH: f68701b76c72b34e
SCOPE: delta added-exercise from d5da62db5dfdd014 base 7c23a78e2fbb

## Blocking

## Polish
- exercises.json:351 (fy3-8-L2-11, option $10^{1}\,\text{m}$) — the feedback says "Taulukon potenssi on $10^{-6}$", but the task gives $\alpha$ itself — say "Annetun kertoimen potenssi".
- solutions.md (fy3-8-L2-11, Periaate) — the formula $\Delta l = \alpha l_0 \Delta T$ assumes the rail is free to expand, as the lesson's bridge example says, and that the 1 km total is made of jointed lengths. Add "kun kiskot saavat laajentua vapaasti" to the Periaate.

## Checked
- fy3-8-L2-11: the right law. The Periaate gives the range in which it holds ($40\,\text{K}$, below about $100\,\text{K}$), as the lesson and the guardrail ask.
- Recomputed: $12\cdot10^{-6}\cdot1000\cdot40 = 0{,}48\,\text{m}$, so the order of magnitude is $10^{0}\,\text{m}$. With $\Delta T = 30\ldots50\,\text{K}$ the change is $0{,}36\ldots0{,}60\,\text{m}$, the same decade.
- Distractors recomputed, each really wrong and its feedback right:
  - without $\Delta T$: $0{,}012\,\text{m}$
  - with $4\,\text{K}$: $0{,}048\,\text{m}$
  - with $10^{-5}$: $4{,}8\,\text{m}$
  - The 313 K reason gives $3{,}76\,\text{m}$, about $3{,}8\,\text{m}$.
  - Exactly one option and one reason are correct.
- The head estimate honestly notes that rounding each factor gives a tenfold error, and it is followed by the exact calculation.
- km → m conversion right. "About 1 cm per kelvin per km" is right ($1{,}2\,\text{cm}$).
- answers.py: the asserts match my own decade computation.
- The hash was the same at the start and the end.
