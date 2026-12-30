VERDICT: PASS
CONTENT-HASH: c673c7facac18142

## Blocking
None.

## Polish
- exercises/solutions.md:292 (fy3-13-L2-09, Vastaus) — the reading accuracy is 'noin 1 kPa', but the new 8 % tolerance corresponds to 2 kPa, and fy3-3 now says 2 kPa for the same figure — write 'noin 2 kPa' and 'noin kaksikymmentä celsiusastetta'.

## Checked
- Delta review: L2-09 (tolerance) and L3-05 (Vastaus), read with their tasks and solutions; other tasks not re-read.
- L2-09: θ₀ = −75/0,275 = −272,7 °C; 8 % accepts −250,9…−294,5 °C, and a last point read as 100,5–104,5 kPa gives −294,1…−254,2 °C, so the tolerance fits the figure. The solution's percentage agrees with exercises.json.
- L3-05: −6,4/0,3660 = −17,49 °C and 1,0/0,3660 = 2,73 °C; −17,5 ± 2,7 °C and −17 ± 3 °C are both consistently rounded, and the new reason for the decimal is right.
- answers.py values agree with the recomputed ones.
- Hash the same at the start and the end.
