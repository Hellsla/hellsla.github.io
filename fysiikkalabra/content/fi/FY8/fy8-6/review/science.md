VERDICT: PASS
CONTENT-HASH: 87f6de9f4b819a46

## Blocking

## Polish
- inquiry.json virhe, feedback of the correct option — "lähes vakiosuuruinen ero näkyy vakiotermissä b, mutta kulmakerroin h/e pysyy" overstates it. The differences run from −0,06 to −0,12 eV, so the slope is 2,0 % below h/e. — write "kulmakerroin muuttuu vain vähän".
- exit-ticket.json q1 — a real 405 nm GaN laser diode usually turns on above hc/(eλ). The clause "tämän luvun aineistoissa … hieman tätä pienempi" is hedged but sits under a laser-diode question. — ask about a violet LED, or drop the clause.
- lessons/FY8/fy8-6/lesson-answers.py, koe-2-slope comment — "55,6 mA/V" is the slope far above U_k. The fit over 2,00–2,40 V gives 55,4 mA/V; only the comment is wrong.

## Checked
- One script with my own formulas: k = 4,054·10⁻¹⁵ V s, b = −0,050 V, h = 6,49·10⁻³⁴ J s (−2,0 %). A line forced through the origin gives 6,36·10⁻³⁴ J s, so that distractor's feedback is right.
- koe-1 at 2,20 V: 17,8 / 13,9 / 11,1 / 0,109 / 0,0002 / 0 mA. koe-2: U_k is 1,879 V (fit) and 1,880 V (two points), so 1,88 ± 0,03 holds.
- Worked example 6,515·10⁻³⁴ J s (−1,7 %); transfer task 953,8 nm and its mistakes; check 2 6,675·10⁻³⁴ J s; exit ticket q1 3,06 V; pysähdy boxes 1,4 / 2,48 V / 6,7·10⁻³⁴ J s.
- The previous blocking item is fixed: `exit-1` now computes hc/(e·405 nm) = 3,06 V.
- Figures checked from their pixel coordinates. sovitus: points and line match k and b. iu: crossings at 1,88 / 2,30 / 2,52 V, slope ≈ 1/(18 Ω). spektrit: LED at 629 nm, FWHM ≈ 20 nm; laser at 649 nm. ryhma: line through (4,6; 1,80) and (7,0; 2,80).
- sim.js implements the softplus model and the LED table; simState gives lambda, U and I in mA; the 30 mA warning works. The circuit is right: the diode is forward-biased and the voltmeter is across the LED. koe-1 locks U and koe-2 locks λ, so each varies one parameter.
- Each choice item has exactly one correct option, and every distractor's feedback gives the right reason.
- Mechanism: E_g sets the photon energy; the excess energy "muuttuu sisäenergiaksi, joka siirtyy lämpönä"; U_k < hf/e is not presented as general.
- Scope stays within FY8. The hash was the same at the start and the end.
