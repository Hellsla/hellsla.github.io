VERDICT: PASS
CONTENT-HASH: b15024ef54bdee8f

## Blocking

## Polish
- assets/sims/fy6/fy6-4/sim.js:141 — the glow saturates at 0,5 W (`Math.min(1, Pw / 0.5)`). With U = 12 V, or in parallel at 6 V with R2 ≤ 70 Ω, resistors whose powers differ clearly both glow at full orange, yet inquiry.json:112 says "Mitä suurempi teho …, sitä oranssimpana se hehkuu" — scale the glow to the slider range's maximum power (14,4 W), for example on a square-root scale, or limit the howto's claim.
- lesson.md:13 — "kuinka paljon kunkin varauksen sähköistä energiaa muuttuu": voltage is energy per unit charge — "kuinka paljon sähköistä energiaa varausyksikköä kohti muuttuu" (C-level, not an error at this level).
- lesson.md:103 — "on aina yli 100 Ω": the graph starts at R2 = 0, where the series total is exactly 100 Ω — "vähintään 100 Ω".
- assets/sims/fy6/fy6-4/sim.js (`sig`) — values below 1 get two decimals, so U = 1 V, R1 = 10 Ω, R2 = 200 Ω in series gives U1 = "0,05 V" (one significant figure), although the comment says three. The experiments do not use such values.

## Checked
- One script recomputed every number of lesson.md, inquiry.json and exit-ticket.json with my own formulas: the worked example (30 Ω, 90 Ω, 0,10 A, 3,0 V, 0,033 A; check 0,067 A and 6,0 V), siirto 0,30 A (mistakes 0,109 A and 0,598 A ≈ 0,60 A), tarkistus-2 5,4 V (3,6 / 4,5 / 9,0 V), virhe 12 Ω, the misconception's 0,20 A, the exit ticket's 115 Ω and 40 Ω, and the rows of koe-1 and koe-2. All agree with lesson-answers.py and the text.
- Graph: to scale as its label says (pixels recomputed: series line 100 → 300 Ω; parallel curve 33,3 / 50 / 66,7 Ω at 50 / 100 / 200 Ω; dashed line at 100 Ω).
- Circuit figures (series, parallel, mixed with R23, siirto: 20 Ω in series with 60 Ω ∥ 30 Ω at 12 V): topology, plates and the conventional current direction are right and match the tasks.
- Both formulas are derived symbolically from U = U1 + U2 and I = I1 + I2. The conditions (ideal battery, wires without resistance) are stated in Ydinajatus, the worked example, siirto, ennuste 2 and the model box.
- Causality: charge is conserved, so current is not used up. Energy goes into internal energy and is transferred as heat (P1 wording).
- Each choice item has exactly one correct option, and every distractor's feedback is right (kertaus, ennuste 1–2, virhe, tarkistus-1).
- The experiments lock mode, U and R1 and vary only R2. simState gives I1mA, I2mA, U1, U2, ImA and R at those values.
- sim.js: solve() is the lesson's model in all three modes. Dot flux is proportional to each wire's current, so the branch currents add up to the main current, also above 0,6 A (common scaling). The model box says the dots are not the drift speed and that electrons move the other way.
- The model answers of johtopäätös and tarkistus-3 and the criteria agree with the theory; the sim's numbers are called model values.
- The content hash was the same at the start and the end.
