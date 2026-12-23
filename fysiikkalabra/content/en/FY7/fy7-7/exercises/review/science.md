VERDICT: PASS
CONTENT-HASH: 587462c14547afe0

## Blocking
None.

## Polish
- content/en/FY7/fy7-5 and fy7-6 (outside this set) still write the average voltage as $e_\text{ka}$ — this set now writes $e_\text{avg}$ — use the same subscript there: "$e_\text{ka}$" → "$e_\text{avg}$".

## Checked
- L2-06 recomputed: prediction 8.2 V, |8.0 − 8.2| : 8.2 = 2.439 %. With tolerance 0.02 the accepted range is 2.39–2.49 %: 2.4 is accepted, 2.5 (deviation divided by the measured value) is not. The task asks for the deviation from the prediction, so this is right.
- L3-02: 40 W = (40 V)² : 40 Ω uses the peak value; right 20 W. L3-05: 113.7 W = (150.8 V)² : 8.0 Ω; right 56.85 W. The new feedback names this error and the right rule (average power from rms values) for both.
- solutions.md: only the subscript ka → avg changed; 4 · 0.00025 Wb : 2.0 s = 0.50 mV and : 0.50 s = 2.0 mV recomputed.
- Answers, tolerances, mistake values and the numbers of the solutions are the same in fi, en and fi-easy (compared by script).
- Delta review of the diff and the solutions it touches. Hash 587462c14547afe0 at the start and the end.
