VERDICT: FAIL
CONTENT-HASH: 0e6a79457510b5c8

## Blocking
- content/fi-easy/FY2/fy2-5/exercises/solutions.md:228 — (A) wrong intermediate value in the changed line: $m_\text{p} = 47\,880\,\text{MJ} : (0{,}85 \cdot 17\,\text{MJ/kg}) = 3313{,}49\,\text{kg}$, i.e. $3313{,}5\,\text{kg}$, not $3313{,}1\,\text{kg}$; the difference is $4023{,}5\,\text{kg} - 3313{,}5\,\text{kg} = 710{,}0\,\text{kg}$, not $710{,}4\,\text{kg}$. The final $\approx 710\,\text{kg}$ is right. — write $4023{,}5\,\text{kg} - 3313{,}5\,\text{kg} = 710{,}0\,\text{kg} \approx 710\,\text{kg}$, and show line 224's $m_\text{p}$ as $3313{,}5\,\text{kg}$ (and line 228's $m_\text{p}'$ as $4023{,}5\,\text{kg}$) so the rows quote the numbers that are subtracted.

## Polish
- Earlier open items (exercises.json:149 L2-05 "tehollinen lämpöarvo … oikeasti saadaan lämmitykseen"; L2-05/L3-01 substitution into the derived form) are unchanged.

## Checked
- Hash 0e6a79457510b5c8 at the start and the end.
- Recomputed in one script: $E_\text{hyöty} = 13\,300 \cdot 3{,}6 = 47\,880\,\text{MJ}$; pellets at 0,85: 3313,49 kg; at 0,70: 4023,53 kg; difference 710,03 kg; oil at 0,90 with 40,6 MJ/kg: 1310,3 kg.
- answers.py: only the L3-04 comment changed (4023,5 kg, right); the computed answer is unchanged (3313 kg -> 3300 kg).
- Answer row (3300 kg, 1300 kg, about 710 kg) unchanged and right.
