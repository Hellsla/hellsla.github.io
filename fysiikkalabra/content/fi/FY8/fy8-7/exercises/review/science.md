VERDICT: PASS
CONTENT-HASH: 9de681a722747ec3

## Blocking

## Polish
- exercises.json:348 (L3-01) — the key 1.855 J is an offset between the limit and the rounded answer, not the computed value; it works only through the half unit of the shown 1,9 J (1.805–1.905 J), so a later change of the shown answer's figures would reject the limit 1.806 J — keep the explaining comment in answers.py with it.

## Checked
- Delta review: the only changed task is L3-01 (answer, answer step, its answers.py line); I read its task text and whole solution. Unchanged tasks stand on the earlier PASS.
- L3-01 recomputed: N/2 = 5.0e18 ions, one 550 nm photon 3.6118e-19 J (2.25 eV), E = 1.8059 J. The lower level is the ground state, so more than half of the ions must be lifted and N/2 is the limit.
- Rounding: "vähintään" is rounded up to 1.9 J with two figures from 1.0e19; the solution gives the limit 1.81 J and the reason. It matches row 18 of the approved list.
- Answer check run with `flJudge` and the step from the shown answer: 1.8059, 1.806, 1.81 and 1.9 accepted; 1.8 gives "Lähellä"; 3.612 (all ions lifted, recomputed) gives its own hint. The shown answer is 1,9 J.
- All 20 numeric answers agree with answers.py within tolerance.
- Hash the same at the start of the judged version and at the end. The set was edited during my first reading, so I made the packet again and judged the new version.
