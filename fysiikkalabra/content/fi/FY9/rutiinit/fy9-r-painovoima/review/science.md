VERDICT: PASS
CONTENT-HASH: bf722895bdec826f

## Blocking
None.

## Polish
- Integer inputs with trailing zeros (100, 900 g; 400, 900 N) count as 3 sn under NOTES.md §2. This is consistent, since step 6 states the count.

## Checked
- Round 2 delta. Earlier Blocking 1 is fixed in fi, en and fi-easy: step 7 of g-kg, g-g and g-kn now writes G/m ≈ g m/s² (N/kg = m/s², so it is dimensionally right). No N/kg remains. fi-easy g-massa checks with mg ≈ G.
- New text: "Pieni esine painaa korkeintaan noin 10 N" is true (g-g max 8.83 N, recomputed). "Yhden tonnin massaisen kappaleen paino on noin 10 kN" is true (9.81 kN). The fi-easy heading stray full stop is fixed.
- Regenerated packet: I recomputed all 1181 rows (answer rounded half up to sn, every error value): 0 mismatches, and no error value within 5 % of its answer. Ranges per context: book 2.94–19.6 N, bicycle 78.5–196 N, car 7.85–24.5 kN, lorry 147–392 kN, person 40.8–91.7 kg. All plausible.
