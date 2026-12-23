# Science review: fy9-tasavirta, English slides

VERDICT: one change recommended (medium); no error in physics or numbers.

## Checked
- Recomputed: R23 = 6.0 ohm; R = 10 ohm; I = 1.8 A; U23 = 10.8 V; I2 = 1.08 -> 1.1 A (15 ohm branch 0.72 A, sum 1.8 A). Series 12 V: I = 0.20 A, 4.0 V + 8.0 V. Cabin: 0.50 A + 4.0 A = 4.5 A; 200 h (8.3 days), 22.2 h. 1 kWh = 3.6 MJ. All agree.
- Formulas, units, symbols, decimal points; prediction answer (ideal source stated); lamp I(U) curve; (I, U) line and its slope.
- All 15 screenshots: source polarity, current arrows, meter connections and figure labels are right.
- Simulation fy6-4: offers one resistor / in series / in parallel, main current readout, dot speed proportional to current. Defaults 40 mA in series, 180 mA in parallel, so title and notes match. Read from the code and one screenshot, not run.
- Finnish vs English, slide by slide: meaning kept except the item below.

## Findings
1. MEDIUM, slide `ratk`, heading b)
   - Current: `b) Parallel branches share the voltage`
   - Replace: `b) Parallel branches have the same voltage`
   - Why: "share the voltage" can be read as "divide the voltage", which is the series case and Mistake 2 of this deck. The unit's inquiry.json uses "the source voltage is shared between" in exactly that dividing sense. Finnish: "Rinnan on sama jännite".

## Optional, not needed
2. LOW, slide `kooste`
   - Current: `First work out the **circuit**.`
   - Replace: `First work out the **connection**.`
   - Why: Finnish "kytkentä"; unit.md says "work out the connection first".
3. LOW, slide `paristo`, title
   - Current: `Battery and rechargeable battery`
   - unit.md heading is "Battery and accumulator". The slide wording is the better English; keep it.
