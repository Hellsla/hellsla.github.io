VERDICT: PASS
CONTENT-HASH: b03f2097b3df50df

## Blocking
None.

## Polish
- solutions.md:239 (L2-09, reasonableness) — with the line of L3-04 (0.040 Ω per kilometre of line) 4.0 Ω is a line of 100 km, not hundreds — "Muutaman ohmin resistanssi sopii satojen kilometrien voimajohdolle." → "Muutaman ohmin resistanssi sopii noin sadan kilometrin voimajohdolle."

## Checked
- L2-09 recomputed: P_h = 0.020 · 200 MW = 4.0 MW, I = 1000 A, R = 4.0 Ω; it agrees with answers.py, the key and the solution. At 100 kV the share is 8.0 %, as the check says.
- Figure loss-graph-curve drawn and looked at: the curve is 4.0 Ω · P/U², so it passes (200 kV; 2.0 %) and (100 kV; 8.0 %), both grid points; the description says the same and neither gives R.
- L3-05: P₀ = 0.6 kW, a = 1.3/6400 = 2.03 · 10⁻⁴ kW⁻¹, P_out = 54.35 kW. The reason for the row is right: a loss read to ±0.1 kW has the smallest relative error where the loss is largest.
- L3-05: rows 20, 40 and 60 kW give 49.0, 56.6 and 55.5 kW. Tolerance 0.1 accepts 48.9–59.8 kW, so every defensible row passes, and 60 kW read straight from the table does not.
- All added mistake values recomputed: 4600 V, 1.391, 12 500 A, 0.3 kV, 320 and 960 MW, 420 and 3360 kW, 3 025 000 kW, 92 000 mA, 20 A, 39.67 and 4.408 MW, 300 %, 1.818, 2.172 and 0.657 million €. Each feedback names the right error; none is within a right answer's tolerance.
- Answers, tolerances, mistake values and the numbers of the solutions are the same in fi, en and fi-easy (compared by script).
- Delta review of the diff and the solutions it touches. Hash b03f2097b3df50df at the start and the end.
