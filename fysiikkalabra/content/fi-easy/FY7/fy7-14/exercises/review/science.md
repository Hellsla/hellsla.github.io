VERDICT: PASS
CONTENT-HASH: e9e91151040f3915

## Blocking

## Polish
- exercises/exercises.json (fy7-14-L2-09, text) — the solution lists "kohtisuora tulo" under Annettu and uses air < coating < glass, but the task states neither perpendicular incidence nor the glass index. The order of magnitude does not depend on either detail in practice — add "Valo tulee kohtisuoraan" to the task, or move the condition from Annettu to Oletukset only.

## Checked
- New task L2-09 recomputed: d = λ : (4n) = 99,64 nm = 9,96·10⁻⁸ m, so 10⁻⁷ m; for 500–600 nm 9,06·10⁻⁸–1,09·10⁻⁷ m, same decade.
- L2-09 options: 9,96·10¹ m, 9,96·10⁻⁵ m and 5,5·10⁻⁷ m give the decades 10², 10⁻⁴ and 10⁻⁶ under the stated rounding rule; exactly one option is right.
- L2-09 reasons: one is right; λ : 4 = 137,5 nm gives the same decade, and its feedback says the reasoning is wrong. The two-inversion condition 2nd = λ/2 is right.
- All rewritten Kaava blocks read in the file as aligned rows: each condition matches its number of inversions, and each rearrangement is correct (L1-02 to L3-06).
- L3-04: exact film formula gives 5,67 % at 450 nm and 529 nm, so the change from 5,8 % to 5,7 % is right; thin-film limit 2,01 %, amplitudes 0,19 and 0,05 confirmed.
- L3-02, L3-03, L3-05, L3-06 recomputed: 90,06 %, 592,1 nm, 12,44 µm (key 12,42), 350,4 nm; all agree.
- Other keys of the changed solutions recomputed from the solutions' given data; all agree with answers.py.
- Curves recomputed from the figure code: coating minimum 1,26 % at 497 nm, soap minimum 466 nm, maximum 7,7 % at 621 nm; they match the readings in L2-08 and L3-06.
- The other solution changes are paragraph splits with the same physics.
- Hash e9e91151040f3915 at the start and at the end (`--exercises --lang fi-easy`).
