VERDICT: PASS
CONTENT-HASH: 32447b8a112a946a

## Blocking

None.

## Polish

None.

## Checked

- Delta review: `akt-f18` now uses picograms and MBq, with contexts `pet`, `elain` and `tutkimus`. The earlier polish item on the laboratory activity is fixed.
- All 300 `akt-f18` rows recomputed with my own code (ln 2/(110·60 s) · m·10⁻¹² g/18.0 g/mol · N_A): answers and all three error values match, none within 3 % of the answer. Four hand tests agree.
- Activities: PET dose 176-351 MBq, animal dose 5.27-21.1 MBq, laboratory sample 3.51-35.1 MBq. All are realistic.
- Number of nuclei 3.3·10¹⁰ to 3.3·10¹²: the stated range 10¹⁰-10¹³ is right. About 10⁻⁴ of them decay per second, so "vain pieni osa" is right.
- Conversions 1 pg = 10⁻¹² g and 1 MBq = 10⁶ Bq, the substitution and the new feedback `akt-f18-ei-pg` are right in fi, en and fi-easy.
- Not redone: `akt-i131` and `akt-tc99m`, which are unchanged.
