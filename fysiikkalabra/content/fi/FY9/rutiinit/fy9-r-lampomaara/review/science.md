VERDICT: PASS
CONTENT-HASH: c699eccb29fe1639

## Blocking
None.

## Polish
- Aluminium 897 J/(kg·K) (CRC) vs 896/900 elsewhere: a small difference (P9), not a contradiction.

## Checked
- `rutiini-hash` was the same at the start and the end: c699eccb29fe1639.
- Text-only delta, judged from the diff: no number, range, formula or `{{…}}` placeholder changed, so the earlier recomputation of all rows was not repeated.
- Unit macros in fi, en and fi-easy are now $\text{J}/(\text{kg}\cdot\text{K})$ and $\text{kJ}/(\text{kg}\cdot\text{K})$: the brackets put K in the denominator, and J or kJ is right in each place. None of the old form is left.
- lampomaara-m step 7: kJ/(kg·K) · kg · K gives kJ, still right.
- `kylpy`: "Pesuvadissa on vettä … Vettä lämmitetään niin, että sen lämpötila nousee" describes the same heating of the same water as the English text. The temperature rise is the water's, as $Q=cm\Delta T$ needs.
- "joulejen", "Joulet", "jouleina": inflection only; 1 kJ = 1000 J is still stated correctly.
