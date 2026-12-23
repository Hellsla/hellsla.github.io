VERDICT: PASS
CONTENT-HASH: 9cab172a976886c9

## Blocking

## Polish
- solutions.md:387 (fy3-15-L2-10) — "reading the heating value a tenth too small" can mean 10 % too small, which gives 1900 t, not $10^{4}\,\text{t}$ — "as a tenth of its value" (wording, unchanged text).

## Checked
- Delta: only fy3-15-L2-10 changed (Principle, feedback of the correct option, feedback of the "always rounded up" reason; closeness → the factor-3 rule); this resolves the earlier Polish items on it. The rest was not reviewed again.
- Recomputed: 200 MW/0.400 = 500 MW; · 86 400 s = 4.32·10^13 J; /(25 MJ/kg) = 1.728·10^6 kg = 1728 t, 1.7 < 3 → 10^3 t = the correct option.
- "The next larger power only when the factor is greater than 3" refutes the "always rounded up" reason correctly; 10^6 kg = 10^3 t.
- Principle, conclusion and both feedbacks now state one rule.
- answers.py exits without error. The hash was the same at the start and the end.
