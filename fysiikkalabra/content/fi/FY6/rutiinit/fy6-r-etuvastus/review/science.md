VERDICT: PASS
CONTENT-HASH: 11d61f0b1f5e82b4

## Blocking
- None.

## Polish
- With a source of 10.0 V or more the difference can have only two significant figures (`resistanssi#0281`: 10.0 V − 2.00 V = 8.0 V), yet three are given. The template fy6-r-sisainen-resistanssi uses the difference rule. The 2 % tolerance accepts both, so no correct answer is rejected; a constraint or two decimals for U would remove the inconsistency.
- `virta`: up to 42.4 mA (#0298), above the usual 20–30 mA of an indicator LED. A larger lower limit for R at 12 V would avoid it.

## Checked
- All generated rows and every hand test recomputed from the task data with own formulas in one script: 0 mismatches. (300 + 300 rows).
- LED voltages 1.80–3.30 V, currents 5–25 mA and resistances 72.9–999 Ω realistic; the source voltage always exceeds the LED voltage.
- Series circuit: voltage shared, same current; treating the LED voltage as given is a suitable model.
- Error models (no subtraction, addition) give the listed values; feedback right.
- Picture: conventional current leaves the long (positive) line, passes R and the LED in its forward direction, light arrows outwards: right.
