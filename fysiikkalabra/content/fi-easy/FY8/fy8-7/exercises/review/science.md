VERDICT: PASS
CONTENT-HASH: 49cedfcb442ecaa4

## Blocking

## Polish
- exercises.json:348 (L3-01) — the key 1.855 J is an offset between the limit and the rounded answer, not the computed value; it works only through the half unit of the shown 1,9 J (1.805–1.905 J), so a later change of the shown answer's figures would reject the limit 1.806 J — keep the explaining comment in answers.py with it.

## Checked
- Delta review of everything changed since my last PASS: L3-01, the mistake hints, the unit of L3-02 and task wording. Unchanged content stands on the earlier PASS.
- L3-01 recomputed: 5.0e18 photons of 3.6118e-19 J, E = 1.8059 J. "Vähintään" is rounded up to 1.9 J; the solution gives the limit 1.81 J and the reason. Matches row 18 of the approved list. The principle now calls N/2 the limit, which is right: more than half must be lifted.
- Answer check run with `flJudge` and the step from the shown answer: 1.8059, 1.806, 1.81 and 1.9 accepted; 1.8 gives "Lähellä". The shown answer is 1,9 J.
- Mistake values recomputed: 131.7 and 24.06 %; 0.6231; 751.5 nm (0.35 eV subtracted from 2.00 eV); 3.612 J; 4.068e18 and 2.678e18 1/s; 75 %. All agree, none is accepted, and the hints name the right errors.
- L3-02: the unit 1/s is right for photons per second.
- L2-08 wording: one point for one laser; 3.9e15 · 3.8201e-19 J = 1.49 mW, unchanged.
- Fibre laser: "aineessa syntyvä lämpöteho" is right. The other text changes only drop a label.
- All 20 numeric answers agree with answers.py within tolerance.
- Hash the same at the start and at the end of judging this version.
