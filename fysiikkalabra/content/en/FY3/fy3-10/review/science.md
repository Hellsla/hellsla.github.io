VERDICT: PASS
CONTENT-HASH: 589353c33ab5fef2

## Blocking
None.

## Polish
1. Simulation: a value is recordable as soon as the average has run 0.5 s, and it can then still be off by over 10 % (1.12 against 1.00 in one run; about 1 % after 2 s). A hint to wait for a steady reading would help.

## Checked
- Answers recomputed: 0.207 mol; 0.83 g; R 8.30; pV/(NT) constant in the table; N = 50 (mistakes 200, 71 and 25); 2645 kg (mistake 9870); ratio 3.0 (mistakes 2.25 and 1.69); 0.601 mol; +7 %; speed ratio 2.7.
- pV = nRT is stated with kelvins, absolute pressure and the ideal gas condition.
- Experiments vary N, T or V alone; the simState keys match.
- Simulation run: after a change to N = 200 the pressure is withheld while the average settles; simAdapter.get() has no pMeasured key then; later 1.97 to 2.03 against the predicted 2. The gauge itself still shows the running number.
- The Record button itself was not pressed; that a row is refused without the key is inferred from the adapter code.
- Limits: the preview page used was the Finnish one (same sim.js; the English build had not finished); captures were not viewed, figures were judged from their source and coordinates.
