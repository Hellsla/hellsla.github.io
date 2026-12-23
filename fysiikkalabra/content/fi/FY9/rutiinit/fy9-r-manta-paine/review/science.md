VERDICT: FAIL
CONTENT-HASH: 21998c23efb515b7

## Blocking

1. **A**, `mp-m-ei-g` feedback. A student who divides by g but converts nothing gets Δp·A/g, which is 1.9 % from this error value (Δp·A/10). `mp-m-ei-muunnosta` no longer catches it, so in all 300 rows the page falsely says that g is missing. The slips cannot be separated by value; the text must fit both.
   - NOW: "$g$ puuttuu: paino on $mg$, joten $m=\Delta p\,A/g$."
   - NEW: "Tarkista yksiköt ja jako $g$:llä: $m=\Delta p\,A/g$, jossa $\Delta p$ on pascaleina ja $A$ neliömetreinä." (same in en and fi-easy)

## Polish

- `mp-m-ei-muunnosta` now means kPa converted, cm² not. "Muunna myös neliösenttimetrit neliömetreiksi" would name only that slip.

## Checked

- Delta review: one error formula changed (`mp-m-ei-muunnosta`: Δp·A/g → Δp·1000·A/g).
- All 900 rows and 12 tests recomputed with my own formulas: 0 mismatches.
- `templates/rutiini.js`: nearest error value within 2 % decides the feedback.
