VERDICT: FAIL
CONTENT-HASH: 1e3fc57405c7ee2c

## Blocking
- assets/sims/fy6/fy6-2/sim.js:998 (`UV`, and `ImA` the same way) — A: the measured key is `Number(reading.toFixed(dec))`, so the range's resolution is lost before the value reaches the table. inquiry.js `fi()` then formats 1.5 as "1.50". In koe-3 (inquiry.json, the step whose only variable is the range) the recorded table shows $U = 1.50\,\text{V}$ on both the 20 V and the 2 V range. The display shows 1.500 V, and the lesson says the 2 V range gives "1.500 V". The data the student records contradicts the very point the experiment is there to show (resolution). — Fix: export the display string for the measured keys, e.g. `UV: R.mode === 'V' ? (typeof st.reading === 'number' ? st.reading.toFixed(R.dec) : st.reading) : '–'`. Do the same for `ImA` in mA at 0.1 mA, or as the shown string. Then update the sim assertions.

## Polish
- assets/sims/fy6/fy6-2/sim.js:958 — the fuse state is stateless, so changing *Batteries* also "repairs" a blown fuse. With the meter across the resistor on 200 mA: N = 3 gives 272.7 mA (fuse blown), and N = 2 gives 181.8 mA, which reads normally. The model box only says the fuse is renewed when the connection or the selector changes. Add "or the number of batteries" to inquiry.json `simulaatio.model`, or keep the fuse blown until the connection or selector changes.
- inquiry.json tarkistus-2 solution — the error limit 6.23 mV is rounded *down* to 6 mV. That is the FY1 rounding rule, but an error limit is a bound. Consider 7 mV, or one sentence saying why rounding down is accepted here.
- lesson.md:304 — "A smaller range cannot be less accurate when … the percentage part of the ranges is the same" also needs the same $n$. Write "the same $p$ and $n$", as at line 218.

## Checked
- I recomputed every sim value in one script with my own formulas, and they match lesson-answers.py: 97.8 mA (200 mA range), 1.500 V and 3.000 V (OL on the 2 V range), 4.49998 V for the voltmeter in series (0.45 µA, lamp out), 136.4 mA for the ammeter across the lamp (lamp 1.24 mW < 4 mW, dark, no fuse), 272.7 mA across the resistor (fuse), 4.5 A across the battery (fuse).
- Worked example 0.0275 → 0.03 V and 0.0095 → 0.010 V; relative limits 2 % and 0.67 %; about a third. Symbolic form first.
- The error-bands figure is to scale (6000 px/V; 1.47/1.53 at x 120/480, 1.49/1.51 at 240/360).
- siirto 152 %, its mistakes 2 % and 17 %, and the 200 mA case at 2.1 %; tarkistus-2 6.23 mV and its mistakes 4.23 and 24.23; virhe 0.05 V and 0.8 %; exit ticket 0.035 ≈ 0.04 V.
- Prediction 1 and 2: exactly one option correct each, and every feedback's numbers match the model (the 4.50 V and 1.50 V readings, no fuse).
- Lead polarity in the sim: the red lead is upstream at every probe position, so readings are positive and match the text. Conventional current arrows run + → −.
- Experiments 1 and 2 lock the range and N and vary the connection. `simState` gives ImA, UV and lamppu at the initial values.
- Wrong connections (short circuit, the fuse, the lamp lighting again, the voltmeter in series) are consistent across the theory, figure, model answer, tarkistus-1 and the sim.
- Ammeter resistance ~2 % effect (97.8 vs 100 mA) in tarkistus-3 is correct. The guardrail wording "light and internal energy" is used.
- Scope fits FY6 (measurements; resistance only previewed and deferred to Ohm's law).
