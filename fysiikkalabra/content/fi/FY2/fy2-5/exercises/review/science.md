VERDICT: FAIL
CONTENT-HASH: 413d34fdba6f38e6

## Blocking
- content/fi/FY2/fy2-5/exercises/solutions.md:224 — (A) wrong intermediate value in the changed line: $m_\text{p} = 47\,880\,\text{MJ} : (0{,}85 \cdot 17\,\text{MJ/kg}) = 3313{,}49\,\text{kg}$, i.e. $3313{,}5\,\text{kg}$, not $3313{,}1\,\text{kg}$; the difference is therefore $4023{,}5\,\text{kg} - 3313{,}5\,\text{kg} = 710{,}0\,\text{kg}$, not $710{,}4\,\text{kg}$. The final $\approx 710\,\text{kg}$ is right. — write $4023{,}5\,\text{kg} - 3313{,}5\,\text{kg} = 710{,}0\,\text{kg} \approx 710\,\text{kg}$, and show line 220's $m_\text{p}$ as $3313{,}5\,\text{kg}$ (and line 224's $m_\text{p}'$ as $4023{,}5\,\text{kg}$) so the rows quote the same numbers that are subtracted.

## Polish
- Earlier open items outside this delta (L2-08 104 MJ figures, L1-06 distractor, L2-09 axis wording, L3-01/L2-05 substitution into the derived form) are unchanged.

## Checked
- Hash 413d34fdba6f38e6 at the start and the end.
- Recomputed in one script: $E_\text{hyöty} = 13\,300 \cdot 3{,}6 = 47\,880\,\text{MJ}$; pellets at 0,85: 3313,49 kg; at 0,70: 4023,53 kg; difference 710,03 kg; oil at 0,90 with 40,6 MJ/kg: 1310,3 kg.
- answers.py: only the L3-04 comment changed (4023,5 kg, right); the computed answer line is unchanged and still gives 3313 kg -> 3300 kg.
- Answer row (3300 kg, 1300 kg, about 710 kg) unchanged and right.
