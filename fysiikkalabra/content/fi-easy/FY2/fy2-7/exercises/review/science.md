VERDICT: PASS
CONTENT-HASH: 4149fa6e7e5610b2

## Blocking

## Polish
- solutions.md:386 (fy2-7-L2-11, Järkevyys) — "kymmeniä gigajoulea": the result is 16 GJ and the range 7.9…28 GJ, so this overstates a little — "noin kymmenen tai muutamia kymmeniä gigajouleja".

## Checked
- Delta: only the Periaate of fy2-7-L2-11 changed (the over-3 rule). The rest was not reviewed again.
- Recomputed: 0.5 kW · 8760 h = 4380 kWh = 1.58·10^10 J, 1.6 < 3 → 10^10 J = key.
- Range 0.25…0.9 kW: 7.9·10^9 J (7.9 > 3 → 10^10) and 2.8·10^10 J (2.8 < 3 → 10^10). The solution's "aina sama suuruusluokka" now follows from the stated rule.
- "Tarkka luku ei ole tärkeä" still fits: no value lies on the wrong side of 3. The closer calculation uses the same rule.
- answers.py runs. The hash was the same at the start and the end.
