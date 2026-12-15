VERDICT: PASS
CONTENT-HASH: f4ff34f728454cb3

Delta review of the changed tasks under B 312; the rest not re-judged.

## Blocking
None.

## Polish
- s8 part d units_precision writes the result as $m \approx 0{,}101\,\text{kg}$ (plain m) while the calculation criterion now uses m_jäljellä / m_left; using the same symbol would be tidier (optional).

## Checked
- s8 part d: second formula's left-hand symbol is now m_jäljellä / m_left (matches the model solution); the equation, calculation and units_precision texts are consistent.
- Changed criteria in s7 and s8: LaTeX for numbers with units, thin spaces, decimal comma / point, no malformed formulas.
