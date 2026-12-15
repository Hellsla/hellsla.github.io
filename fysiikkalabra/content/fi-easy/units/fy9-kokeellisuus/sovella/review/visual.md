VERDICT: PASS
CONTENT-HASH: 277bc61aef4a85cd

Delta review of the changed tasks under B 312; the rest not re-judged.

## Blocking
None.

## Polish
- None worth changing.

## Checked
- All [NEW/CHANGED] criteria texts in fi-easy (s1 a-c, s2 c, s3 b-c, s4 c, s5 a-c, s7 d, s8 b): numbers with units in LaTeX, decimal comma/point per language, fractions, percent and degree signs well-formed.
- Symbols consistent: mu_0, alpha_0, F, m, g; b = kr with r, k, d; P, t, c, m, Delta T; no symbol used for two quantities. Same meaning and numbers as fi (fi-easy only splits sentences; en matches fi).

## Layout re-review (B 312, formulas moved into aligned blocks, no change to numbers or physics)

## Blocking
None.

## Polish
- Minor: the full stop after the closing `$$` falls outside the maths and may render as a lone "." on its own line. Put it inside the block (`\\ ... \text{kJ}.`) or drop it. The same in all three languages.

## Checked
- diff.patch only: the aligned block is well-formed, with `\,` thin spaces, upright `\text` units, `\cdot`, and a decimal comma where the language needs it (fi, fi-easy). The lead-in sentence ending in "ja" / "and" still reads into the block. The three languages match in structure. I opened no captures.
