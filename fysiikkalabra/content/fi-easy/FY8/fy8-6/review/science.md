VERDICT: PASS
CONTENT-HASH: e6ea08ad0fd74bf3

## Blocking

## Polish
- inquiry.json:746 (virhe, correct option feedback) — "kulmakerroin $\tfrac{h}{e}$ pysyy samana" is stronger than the theory paragraph ("Ero vaihtelee LEDistä toiseen … kokeellinen kulmakerroin voi poiketa"). In this chapter's data the fitted slope is 2,0 % below h/e — write "ei juuri muutu", as the option text does.
- inquiry.json:468 (hook) and hero — LEDs in parallel straight on one supply: in a real circuit each LED needs its own protective resistor, or the red LED takes too much current before the blue one lights. The physics of the claim holds. A short "(kullakin oma suojavastus)" would keep it consistent with "Kynnysjännitteen määrittäminen".
- lessons/FY8/fy8-6/lesson-answers.py:947 — `exit-1` computes 470 nm (2,64 V), but the exit ticket asks about 405 nm (3,06 V, right in the text). Compute the 405 nm value.

## Checked
- One script with my own formulas recomputed the six frequencies, photon energies and offsets (−0,06…−0,12 V), the least-squares fit k = 4,054·10⁻¹⁵ V s, b = −0,050 V and h = 6,49·10⁻³⁴ J s (−2,0 %). It also gave the mistake value k·c = 1,22·10⁻⁶ V m. All match the text and lesson-answers.py.
- Sim model I = (s/R)ln(1+e^((U−U_k)/s)): the koe-1 currents (17,8 / 13,9 / 11,1 / 0,11 / ~0 / ~0 mA) and the koe-2 table (0,19 mA at 1,80 V; 6,73…28,89 mA) match every feedback. The two-point extrapolation gives U_k = 1,880 V (answer 1,88, tolerance 3 %); the 1,7 V mistake is outside it.
- koe-1 locks U and varies λ; koe-2 locks λ and varies U. simState carries lambda, U and I at those values, and the slider range covers 0–3,50 V.
- Worked example: symbolic h = e(U₂−U₁)/(f₂−f₁), 6,515·10⁻³⁴ J s → 6,52 (−1,7 %). The rounded check gives 6,4·10⁻³⁴.
- Siirto: 954 nm. The mistake values 9,54·10⁻⁷ and 1,53·10⁻¹⁶ are right. tarkistus-2: 6,675·10⁻³⁴ → 6,7·10⁻³⁴ (+0,7 %). The ryhma figure's line passes (4,6; 1,80) and (7,0; 2,80). The 6,7·10⁻²⁰ mistake is right.
- Pysähdy items: 1,4; 2,5 V; 6,7·10⁻³⁴ J s. Exit ticket: 3,06 V.
- Figures. iu: intercepts 1,88 / 2,30 / 2,52 V; the red slope ≈ 55 mA/V. sovitus: all six points, the fitted line and the slope triangle are on the line, so "mittakaavassa" holds. spektrit: LED peak 630 nm, laser 650 nm, marked as not to scale.
- Physics: band gap model, hf ≈ E_g, eU_k ≈ hf, colour independent of the voltage, energy above the gap becomes internal energy and is transferred as heat (guardrail wording). The text says why the line has an offset and why its slope may differ from h/e; this is in scope (fotoni, laser-diode measurements).
- All options: exactly one correct option in each choice, and every distractor's feedback is right. The round-1 finding is fixed: the Etsi virhe feedback now speaks of this chapter's data only.
- Content hash was the same at start and end.
