VERDICT: PASS
CONTENT-HASH: e1e3c19b04b4bb66

## Blocking
None.

## Polish
- Overload solutions, step 7: a small overload (rows from 18.0 A) can last long before the fuse opens. The chapter says so ("Pieni ylikuorma voi jatkua pitkäänkin"); the step could too.
- Overload solutions, step 1 names the current as asked, though the question is whether the circuit is overloaded.
- Picture: the dashed grey line under the circuit has no meaning.

## Checked
- Round 2. All 779 generated rows (`rutiini.py review`) and every hand test recomputed from my own formulas with exact decimals (`/tmp/claude-0/s/042844630343/scratchpad/sciA/recomp2full.py`): 0 mismatches in answers, keys, significant figures or error values.
- `physics_phrases.py` on fi, en and fi-easy: 0 findings.
- Earlier Blocking item fixed: the question no longer asks whether the fuse blows but whether the current exceeds 16 A. Question, options, feedback and solution agree in the three languages, and the chapter uses "ylikuormitettu" the same way.
- `ylikuorma-ei`: 179 rows, 12.6–14.0 A; `ylikuorma-kylla`: 300 rows, 18.0–24.1 A. Exactly one correct option in each, far from the limit.
- P_max = 0.230 kV · 16 A = 3.68 kW is right, and P < P_max is equivalent to I < 16 A at constant U.
- `virta`: 4.97–9.12 A, three figures; the error value is the first device alone, as described.
- P = UI for mains devices assumes a power factor near one; the chapter states this.
- Picture: fuse in series in the common wire, three loads in parallel, arrows consistent.
- Hash e1e3c19b04b4bb66 at the start and the end.
