VERDICT: FAIL
CONTENT-HASH: d84c17c57e82

## Blocking
1. **A, false "Oikosulku" (`model.js`, `r.short`).** A normal load is called a short circuit.
   - Ideal 24 V over 1 Ω: "Oikosulku: pariston virta on 24,0 A".
   - 1,5 V (Rs 1 Ω) in series with 24 V and 10 Ω: flagged at 2,32 A, though its terminals are not joined.
   - Fix: for Rs > 0, require `Iout > 0 && |U| <= 0.05 E`. For Rs = 0, require an external resistance `E/Iout < 0.2` Ω instead of 20 A (from the formulas, the test 6 cases keep their result). Add both circuits above as tests.
2. **A, wrong message (`short_ideal`, all languages).** Ideal 6 V and 4,5 V batteries in parallel give "navat on yhdistetty ilman resistanssia". No wire joins the terminals; the source voltages conflict. Fix: a separate message, e.g. "Ideaaliset paristot, joiden lähdejännitteet ovat erisuuret, on kytketty rinnan, joten virta kasvaisi rajatta. Anna paristoille sisäinen resistanssi." Or widen the present text to cover both cases.
3. **A, revealed Rs differs from the true one (`lab.js`, `hide`, `labelOf`).** Rs is drawn in 0,05 Ω steps but shown with one decimal: 0,85 shows as 0,8 and 0,35 as 0,3. A student who correctly measures 0,850 is told 0,8. Fix: draw in 0,1 Ω steps (`Math.round(x * 10) / 10`).
4. **A, real lamp's rated current (`labelOf`).** `num(Un/R, 2)` shows 1,5 V / 100 Ω = 15 mA as "0,01 A". Fix: `eng(el.Un / el.R, 'A')`.
5. **A, dots run backwards at "nopea" (`applyFlow`).** At 390 px the dot gap is 17 px. With 6 A the dots move about 10 px per 60 Hz frame, more than half the gap, so they appear to move against the current. At 1280 px (gap 21 px) the direction is ambiguous. Fix: cap the final speed, after the factor `k`, at about 15 × gap px/s (a quarter gap per frame).
6. **B, dot speed (`model`, item 5, all languages).** "Pisteiden nopeus kasvaa virran mukana" fails below 50 mA and above 5 A, where the speed is clamped. Parallel 500 Ω and 1 kΩ branches at 6 V (12 and 6 mA) look equal. Below 0,1 mA no dots are drawn. Fix: add "Hyvin pienillä ja hyvin suurilla virroilla nopeus ei enää muutu, ja alle 0,1 mA:n virtaa pisteet eivät näytä." Or use a scale that keeps rising.

## Polish
- `model` item 4: with R_A = 1 Ω or R_V = 10 kΩ the claims weaken. Say "lähes oikosulkee sen", and "jos R_V on paljon suurempi kuin muu resistanssi".
- `model` item 5: inside the battery the dots go from minus to plus. Add "pariston ulkopuolella".
- The line fit is on by default, also for a real lamp's curved (I, U) data. Add to `howto`: a line suits only points that lie on a line.
- The E slider has 0,5 V steps, so after reveal its thumb is off a value such as 5,7 V. Use 0,1 V.

## Checked
- Solver: `virtapiirilabra.test.js` passes (6972 checks). My 20 000 random real-lamp circuits all converged (at most 86 iterations; Kirchhoff's current law within 5e-8 relative).
- All six presets in the browser at 390 and 1280 px: readings and signs are right.
- Load curve with 6 V, 0,8 Ω: fit U = -0,800 V/A · I + 6,00 V, right.
- Lamp formula, terminal voltage, meter polarity, units, three-figure formats, resistor colour bands and diagram symbols (code and texts, fi/en/fi-easy): right apart from the items above.
