VERDICT: PASS
CONTENT-HASH: a21262e2c948e85f

## Blocking
None.

## Polish
- exercises/solutions.md, L1-06 — "at most about $1\,\text{V}$" holds for a silicon diode, not for an LED (carried over).

## Checked
- Delta review: judged the diff in the context of its tasks; unchanged solutions were not read again line by line.
- Reverse direction: no current, so no voltage over the resistor and 9.0 V over the LED; the resistor limits the current only after a breakdown: right.
- Operating point: the resistor's current against U_D is a straight line (load line) and crosses the curve at 2.02 V, 13.8 mA.
- 95 Ω, 8.3 mA, 250 Ω, 387 Ω, 36 %, 25 %, 4683 kWh and 87.7 %; the mistake values match the errors they name.
- All numeric answers agree with answers.py, and answers, tolerances, mistake values and correct options are the same as in the reviewed Finnish version.
- Hash the same at the start and at the end.
