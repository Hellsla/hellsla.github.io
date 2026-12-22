VERDICT: FAIL
CONTENT-HASH: bf697be1ad2ae3f4

## Blocking

1. **A. The key is physically absurd in many rows** (plan part 9, science point 3). A real key has a mass of about 10–30 g and a volume of a few cm³. Context `avain` gives:
   - tu-rho: m up to 300 g (row 0149), volume 11–82 cm³; 71 of 150 rows are over 100 g.
   - tu-m: mass up to 821 g (row 0145: volume 92.5 cm³); 114 of 150 rows are over 100 g.
   - tu-v2: m up to 200 g.

   The en text says "key", so it cannot be read as a wrench. Fix: replace the key with an object that fits the range (e.g. a metal weight or metal block), or narrow the range.

## Polish

- Context `mutteri`: up to 999 g and 152 cm³ (tu-m), a very large nut for a measuring cylinder. A metal piece would suit the range better.
- tu-rho allows 2.00–2.60 g/cm³ (98 of 300 rows). No common metal used for keys or nuts has such a density; a lower limit of 2.70, as in the other variants, would support the reasonableness sentence.
- With V_2 ≥ 100 mL (read to 1 mL) and a rise below 100 mL, the rise has only two significant figures (row 0160: 122 − 87.6 = 34 mL; 96 rows in tu-rho, 73 in tu-m). "Three in the given values, so three in the answer" is then generous. Readings with equal decimals would avoid it.

## Checked

- All 12 tests recomputed: all match. All 900 rows recomputed with Decimal, round-half-up: answers and error values match. The nearest error value is 22 % from its answer.
- Every error feedback fits its formula; fi, en and fi-easy agree. 1 mL = 1 cm³ is used correctly.
- Displacement principle holds: the object is fully immersed and sinks (ρ > 1 g/cm³ in every row).
- tu-v2: V_2 > V_1 in every row.
- Figure: V_1, V_2 and m agree with the text and the alt text.
