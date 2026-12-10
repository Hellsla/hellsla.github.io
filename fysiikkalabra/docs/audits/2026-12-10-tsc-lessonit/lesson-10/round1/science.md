# Science review: TSC Lesson 10 · Apollo 13 (transatlantic-lesson-10)

VERDICT: PASS

Reviewer: science (Opus), 2026-12-10. Source: packet.md (whole page text). Opened: 3 figures (`l10-failure-chain.svg`, `l10-energy-budget.svg`, `l10-adapter.svg`) and all 31 screenshots (19 × `after-390-NN.png`, 12 × `after-1280-NN.png`).

## Major

None.

## Minor

1. **sol-ex5** (B, mechanism): "A switch made for the lower power may not cut off a heater that now gives five times as much". The NASA Mission Details page gives a different mechanism: "The thermostatic switches started to open while powered by 65 volts DC and were probably welded shut". The switch was rated for 28 V. When it opened at 65 V, the higher voltage and a current about 2.3 times larger welded its contacts. Suggest: "a switch rated for 28 V can weld shut when it opens at 65 V, so it no longer cuts off the heater". The level of the text stays the same.
2. **weight-3** (sig. figs): $0.100\,\text{kg}\cdot9.81\,\text{m/s}^2$ gives $0.981\,\text{N}$. The house rule asks for three significant figures when the data has three, but the page gives $0.98\,\text{N}$. The prose "about $1\,\text{N}$" is fine.
3. **sol-budget** (consistency): the line after "Answer: the shorter trip is 45 h" starts "Check: the plan total is not above 540 W and the reserve is 10 %". That check belongs to the 60 h plan, not to the event. The event also assumes the 12 kWh is lost at the start of the trip, and the event card does not say so. One clause would fix this ("at the start of the trip").
4. **sources / facts** (note only): the three NASA pages do not agree on every detail. "Hard-won Triumph" says "one of three fuel cells" and "two men a day and a half, not three men three days". Mission Details says two of three, and two men for two days against three men for about four days. The page uses the Mission Details values throughout, which is consistent. No change needed, but the review notes should say which page each value comes from.

## Checked

- Recomputed every number in a script, and all of them agree: 200 000 × 1.609 = 321 800 km ≈ 3.2·10⁵ km; 36 000 Wh / 60 h = 600 W; 0.90 × 600 W = 540 W; sum of the minimums 480 W; sum of the full powers 1400 W; model plan 540 W; 540 W × 60 h = 32.4 kWh, so the reserve is 3.6 kWh = 10 %; event 24 kWh / 60 h = 400 W, budget 360 W < 480 W; 0.90 × 24 kWh / 0.480 kW = 45 h, 21.6 kWh = 21.6 kWh; Ex1 5.4 kWh (15 % of 36 kWh, 15 % of 600 W); Ex3 800 W → 720 W, spare 240 W; Ex4 120/28 = 4.29 → 4.3 A; Ex5 (65/28)² = 5.39, 646.7 W → 6.5·10² W; fan 1.5 kWh.
- The formulas P = UI, E = Pt and P = U²/R (with the fixed-resistance condition stated) and 1 Wh = 3600 J are correct. The solutions are symbolic first.
- Checked the Apollo 13 facts against the fetched text of the three NASA pages, and all of them are verbatim-supported: dates 11/13/17 April 1970, about 200 000 miles, "two of three fuel cells … prime source of electricity", 15 min of power, the 45 h lifetime stretched to 90 h, energy cut to 1/5, 20 % of LM power left at jettison, two men for two days against three for about four days, lithium hydroxide, square canisters and round openings, plastic bags, cardboard and tape, 28 V raised to 65 V in 1965 with the switches not modified, the launch-pad test, "other warning signs … went unheeded", "Houston, we've had a problem here", CO₂ reaching dangerous levels before the fix, and the "successful failure" wording.
- Fig. 2 is to scale: 0.4 px/W, with the 480 W bar at 192 px, the 540 W line at x = 256 and the 600 W line at x = 280. Its labels match the text. Fig. 1 matches the facts table. Fig. 3 claims no scale.
- The adapter is safety-framed as shape only, and nothing on the page says it cleans air. The example data is labelled as made-up.
