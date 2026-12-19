VERDICT: FAIL
CONTENT-HASH: d4cc560012583901

## Blocking
- lessons/FY8/fy8-6/lesson-answers.py:79 — (A) `a["exit-1"]` computes hc/(e·470 nm) = 2,64 V, but exit-ticket q1 asks for the violet laser diode at 405 nm (answer 3,06 V, which is correct). So nothing checks the exit ticket's number. — set `a["exit-1"] = h * c / (e * 405e-9)` with the comment `# violet 405 nm: 3,06 V`.

## Polish
- inquiry.json virhe, feedback of the correct option — it says the ≈0,1 V difference "näkyy vakiotermissä b, mutta kulmakerroin h/e pysyy". In this data b = −0,050 V and the slope is 2,0 % below h/e, because the differences range from −0,06 to −0,12 V. — use "siirtää lähinnä suoraa eikä juuri muuta kulmakerrointa".
- exit-ticket.json q1 — a real 405 nm GaN laser diode turns on above hc/(eλ), so "hieman tätä pienempi" does not carry over from the LED data. — ask about a violet LED, or drop the clause.
- lessons/FY8/fy8-6/lesson-answers.py:59 comment — "55,6 mA/V" is the asymptotic slope; the fit over 2,00–2,40 V gives 55,4 mA/V.

## Checked
- One script, my own formulas: fit k = 4,054·10⁻¹⁵ V s, b = −0,050 V, h = 6,49·10⁻³⁴ J s (−2,0 %); koe-2 U_k 1,879 V (least squares) and 1,880 V; koe-1 currents 17,8 / 13,9 / 11,1 / 0,109 / 0 / 0 mA; worked example 6,52·10⁻³⁴ J s (−1,7 %); transfer task 954 nm and its mistakes; check 2 6,675·10⁻³⁴ J s and its mistakes; pysähdy boxes 1,4 / 2,48 V / 6,73·10⁻³⁴ J s.
- A line forced through the origin gives 6,36·10⁻³⁴ J s, so the distractor's feedback is right.
- Figures re-derived from their coordinates: iu (1,88 / 2,30 / 2,52 V, slope 1/18 Ω), sovitus (points, line, b, triangle), spektrit (LED 630 nm with FWHM ≈ 20 nm, laser 650 nm), ryhma (line through (4,6; 1,80) and (7,0; 2,80)).
- sim.js implements the stated model: softplus I–V curve, LED table, simState lambda/U/I in mA, 30 mA warning, diode in the forward direction. koe-1 locks U and koe-2 locks λ, so each varies one parameter.
- Ennuste 1 and 2: exactly one correct option each; every distractor's feedback is right.
- Mechanism: the colour is set by E_g; the excess energy "muuttuu sisäenergiaksi, joka siirtyy lämpönä". The condition U_k < hf/e is stated as "yleensä" and not universal.
- Scope within FY8 (E = hf, eV conversion shown).
- Hash was the same at the start and the end.
