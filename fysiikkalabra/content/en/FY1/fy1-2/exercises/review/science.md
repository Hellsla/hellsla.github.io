VERDICT: FAIL
CONTENT-HASH: 8a3aff7670b50d5b

## Blocking
- exercises.json:354 (fy1-2-L2-09, reason 4 feedback) — A: "$9.6\cdot10^{8}\,\text{m}$, over a third of the way to the Moon" is wrong. The Moon is $3.84\cdot10^{8}\,\text{m}$ away, so $9.6\cdot10^{8}\,\text{m}$ is about 2.5 times the Earth–Moon distance. The Finnish text, content/fi/FY1/fy1-2/exercises/exercises.json:354, has the same error ("yli kolmanneksen etäisyydestä Kuuhun"). — Write "about two and a half times the distance to the Moon".

## Polish
- solutions.md:319 — "about ten centimetres is the scale of a processor circuit": a processor chip is about 1–3 cm, so 10 cm is several times larger than the chip. — Say "a few times the size of the processor chip", or compare it with the size of a circuit board.

## Checked
- Recomputed: $s = c/f = 2.998\cdot10^{8}/3.2\cdot10^{9} = 0.0937\,\text{m}$, mantissa 9.37, so $10^{-1}\,\text{m}$. This is the one correct option.
- R1: the mantissa 9.4 is not in 2.5…3.5. R2: at $f = 2.5\ldots4.0\,\text{GHz}$, $s = 0.075\ldots0.120\,\text{m}$, which is $10^{-1}$ at both ends. answers.py asserts this and runs.
- Each wrong option has a named error, and its number is right: c in km/s with the unit forgotten, $9.4\cdot10^{-5}$ → $10^{-4}$; giga taken as $10^{10}$, $9.4\cdot10^{-3}$ → $10^{-2}$; giga taken as $10^{8}$, $0.94$ → $10^{0}$.
- Reasons: $cf = 9.6\cdot10^{17}$ with unit m/s² is right. 94 mm ≫ 1 mm is right. Exactly one reason is correct.
- The solution derives $s = c/f$ in symbols from $s = ct$ and $t = 1/f$ before substituting.
- The unit chain $\text{GHz}\to\text{1/s}$ is right. The edit to the L1 conversion line (Hz step removed) is right.
- The "at most c" in the task and the constant-speed assumption in the solution agree: the estimate is an upper bound.
- The options and reasons fit 360 px (screenshot L2-1280-10 shows short lines).
- The hash was the same at the start and the end.
