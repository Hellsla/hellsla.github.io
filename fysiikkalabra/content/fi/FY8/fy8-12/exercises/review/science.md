VERDICT: PASS
CONTENT-HASH: 659933a9aa75096b

## Blocking

## Polish
- exercises.json:496 (L3-06, table caption) — "suuruusluokat NIST XCOM -tietokannan vaimennuskertoimista" undersells the data, which the earlier review found equal to the XCOM shares rounded to a whole per cent — for example "laskettu NIST XCOM -tietokannan vaimennuskertoimista".
- answers.py:11 (L1-01, code comment only) — the comment says 18,93 %, the line computes 18,896 %; the answer 18,9 % is right — correct the comment to 18,90 %.

## Checked
- Delta review: only the L2-09 answer line in solutions.md changed; unchanged tasks stand on the earlier PASS.
- L2-09 recomputed: 800 · (1/2)^(30/12) = 141,42 per minute, so 140 with two figures.
- Unit: `min⁻¹` in the answer line equals the task's `unit` and "pulsseina minuutissa"; "pulssia/min" in the substitution is the same unit, as a pulse count is a bare number.
- Notation matches the other count-rate solutions of the set (L1-07, L3-02), which use min⁻¹.
- Tolerance: 140 differs from 141,4 by 1,0 %, inside the 2 % allowed; 141,4 is accepted too.
- Two figures follow from the half-value thickness 12 mm read off the graph; the figure's generator uses 800 per minute at d = 0.
- Reasonableness check: 200 per minute at 24 mm and 100 at 36 mm; 140 lies between them.
- Hash the same at start and end.
