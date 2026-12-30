VERDICT: PASS
CONTENT-HASH: e2ff8c035f29020e

## Blocking
None.

## Polish
- solutions.md (fy3-13-L3-05, model answer c) — "only a fraction of a degree": end points uncertain by ±1.0 kPa each change the slope by up to 0.020 kPa/°C, which moves the result by up to about 1.0 °C (−16.6…−18.5 °C) — write "at most about one degree".
- solutions.md (L2-05, L2-06, L2-07, L3-04, L3-05) — the step is called "Reading the graph" but these tasks have only a table — "Reading the table", as in fy3-6 and fy3-15.
- exercises.json (L3-01) — "the seven-point data" is not identified — add "of the chapter's worked example".
- exercises.json (L2-01) — the task does not say that the flask is sealed, though the solution uses it — "in a sealed flask".

## Checked
- Full review: all 24 exercises, solutions and answers.py.
- All 21 numeric answers recomputed with own formulas; they agree with answers.py and lie inside the tolerance.
- L2-05: least-squares slope 0.363 kPa/°C and zero −274.5 °C. L2-06: six-point fit 0.370 kPa/°C, −269.6 °C.
- L3-01: end points alone of the seven-point data would give 20.2 °C against 18 °C, so the reason given (intermediate bars) is right.
- L3-02: saturation pressure of nitrogen at 67 K is about 24 kPa, matching the line's 24.5 kPa.
- L3-04: limit lines −242.5, −302.0, −258.4 and −279.9 °C; best lines −269.5 and −268.9 °C.
- L1-06, L1-08 and L2-08 have exactly one correct option and right feedback; the line at −100 °C gives 61.6 kPa.
- L2-09 and L2-10: figure code and description give the same five points and no zero-pressure value.
- Guardrails: motion at absolute zero, usually-not-on-a-line, overlap does not prove equality, extrapolation assumption.
- Hash the same at the start and the end.
