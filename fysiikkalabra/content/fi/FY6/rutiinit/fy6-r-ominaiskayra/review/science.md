VERDICT: PASS
CONTENT-HASH: b79151c8eb9e1b0b

## Blocking
None.

## Polish
- U/R gives amperes and the answer is in milliamperes; no step shows A → mA. "1 A = 1000 mA" in the conversion step would help.
- The conversion step computes R, which belongs to the formula or substitution step.

## Checked
- Round 2. All 600 generated rows (`rutiini.py review`) and every hand test recomputed from my own formulas with exact decimals (`/tmp/claude-0/s/042844630343/scratchpad/sciA/recomp2full.py`): 0 mismatches in answers, keys, significant figures or error values.
- `physics_phrases.py` on fi, en and fi-easy: 0 findings.
- Earlier Blocking item fixed: U in `virta-b` is now at most 9.97 V. The largest answers are 199 mA (B) and 499 mA (A), so the check "below 200 mA" / "below 500 mA" is true for every displayed answer. The hand test was changed to 9.97 V → 199 mA.
- The new picture: A passes through (500 mA, 10 V), 20 Ω; B through (200 mA, 10 V), 50 Ω. Linear axes, labels and alt text agree. The hash does not cover the picture.
- Hash b79151c8eb9e1b0b at the start and the end.
