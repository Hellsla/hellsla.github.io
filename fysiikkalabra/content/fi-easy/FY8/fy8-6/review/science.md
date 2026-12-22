VERDICT: PASS
CONTENT-HASH: b9961041fce83b2b

## Blocking

## Polish
- exit-ticket.json:4 — "Tämän luvun aineistoissa mitattu kynnysjännite" refers to simulation data (violet 2,95 V in the inquiry table), which the lesson elsewhere calls model values. — "Tämän luvun malliarvoissa kynnysjännite on hieman tätä pienempi (2,95 V)."

## Checked
- Delta: lesson-answers.py `exit-1` now computes hc/(eλ) at λ = 405 nm, the wavelength exit-ticket.json asks about (the old line used 470 nm, which did not match the question).
- I recomputed it myself with h = 6,626·10⁻³⁴ J s, c = 2,998·10⁸ m/s, e = 1,602·10⁻¹⁹ C: U_k ≈ 3,0617 V. The script prints 3.06172, and the exit ticket's model answer says 3,06 V (hc = 1,9865·10⁻²⁵ J m, eλ = 6,488·10⁻²⁶ C m). All three agree.
- The diff touches nothing else: `tarkistus-1-red`/`-blue` (1,97 eV, 2,64 eV) are unchanged and still right (470 nm → 2,638 eV).
- Consistency: 3,06 V is above the violet LED's model value of 2,95 V in the six-LED table. This matches the lesson's statement that real threshold voltages fall a little below hc/(eλ), and the exit ticket says the same.
- Content hash was the same at the start and at the end of the review (b9961041fce83b2b).
