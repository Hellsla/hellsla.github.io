VERDICT: PASS
CONTENT-HASH: 7a388ffce526bd0f

## Blocking

## Polish
- exercises.json:386 (L3-04) — the key 372.6 THz is an offset chosen to reject 365 THz, not the limit; the check therefore accepts 365.2–380 THz, up to 4 % over the limit of 365.35 THz — a one-sided tolerance in the shared check would be cleaner.

## Checked
- Delta review: the only changed task is L3-04 (answer, answer step, its answers.py line); I read its task text and whole solution. Unchanged tasks stand on the earlier PASS.
- L3-04 recomputed from the task data: photon energies 0.6610, 0.9672 and 1.1335 eV; only m = 3 gives whole numbers (4.00, 5.00, 6.00); f = 13.6 eV / (9h) = 365.35 THz; limit wavelength 820.6 nm, near infrared.
- Rounding: "vähintään" is rounded up to 366 THz, since 365 THz is below the limit. The solution states 365.3 THz, the reason and three figures; it matches row 16 of the approved list.
- Answer check run with `flJudge` (templates/virhe.js) and the step from the shown answer: 365.3, 365.35, 365.4 and 366 accepted; 365 and 365.1 give "Lähellä".
- The shown answer is the solution's 366 THz; the offset key is not picked as the shown answer.
- All 20 numeric answers agree with answers.py within tolerance.
- Hash the same at the start of the judged version and at the end. The set was edited during my first reading, so I made the packet again and judged the new version.
