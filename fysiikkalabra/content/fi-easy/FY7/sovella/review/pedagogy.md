VERDICT: PASS
CONTENT-HASH: 21fd1389f4583a37

## Blocking
None.

## Polish
- s5 a, tick 1: one tick now holds choosing the axes, the line through the origin and the slope (the build's tick check flags fi for this). A student with only some of these cannot tell whether to tick. MEANING: splitting or trimming changes the tick.
- s5 b, graph tick: a gradient taken from a software fit still cannot be ticked. MEANING: adding the fit would widen the tick.
- s5 d, tick 3: it now accepts a 0.01° goniometer or a clearly finer grating on its own, but the model solution presents these only alongside the second order. One "Hyväksytään myös" sentence would show the student they count.
- s3 d, tick 1 detail: it gives the 7.6 cm thickness without the 4500 mm^2 area it follows from, since the tick no longer names the area.
- s1 b, "Hyväksytään myös": the energy route computes W numerically before solving v, although the equation tick says "before substituting numbers".
- s5 c, "Hyväksytään myös": the graph route names only the calculation tick, so whether the equation tick is earned is unclear.
- s5 d, tick 3: the three accepted options are chained with commas and are hard to separate in plain Finnish. Numbering them would help without changing the meaning.
- s3 d, model solution: in m = ρlA the symbol ρ now means density, while the same task uses ρ for resistivity. A distinct symbol or the word "density" at the formula would avoid the confusion.

## Checked
- Delta review from 79fb969f2e: tasks.json is unchanged; solutions.md changes on two lines.
- s1 e: the ratio line is split before "≈ 0,91" for wrapping. Numbers, order and reasoning are unchanged, and the sentence still reads as one chain.
- s2 e: the substitution now gives 0,9549 N (was 0,955 N). It matches answers.py, and the stated answer 0,95 N now follows without an apparent double rounding.
- No rubric, prompt, point or common-mistake text is touched, so the learning demand and self-assessment are as before. The Polish items above are carried over from the previous report and still apply.
