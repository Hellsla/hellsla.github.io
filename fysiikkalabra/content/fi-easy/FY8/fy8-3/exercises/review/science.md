VERDICT: PASS
CONTENT-HASH: 0f81993992cc6740

## Blocking

## Polish
- exercises.json:386 (L3-04) — the key 372.6 THz is an offset chosen to reject 365 THz, not the limit; the check therefore accepts 365.2–380 THz, up to 4 % over the limit of 365.35 THz — a one-sided tolerance in the shared check would be cleaner.

## Checked
- Delta review of everything changed since my last PASS: L3-04, the mistake hints, `exact` on two counts, the new task L2-10, one corrected wavelength and wording (päätetaso). Unchanged content stands on the earlier PASS.
- L3-04 recomputed: only m = 3 gives whole numbers (4.00, 5.00, 6.00); f = 365.35 THz, 820.6 nm. "Vähintään" is rounded up to 366 THz with its reason; matches row 16 of the approved list.
- Answer check run with `flJudge`: 365.3, 365.35 and 366 accepted; 365 gives "Lähellä". The shown answer is 366 THz.
- L2-10 recomputed: v = 2.19e6 m/s, so 10⁶ m/s; the wrong options come from mass in grams (6.9e4), no square root (4.8e12) and eV not converted (5.5e15). One correct option and one correct reason; the feedback numbers are right.
- Mistake values recomputed: 10.2 and 14.45; 13.6, 12.09 and 4.533; 2.852e21; 91.18; 303.9; 248 and 1240; 15.5 and 29.1; 1876 and 273.5; 10.2. All agree, none is accepted by the check, and the hints name the right errors.
- `exact` on the level number 6 and the count 3 is right: both are whole numbers.
- 3→1 is 102.6 nm, so 103 nm is right.
- All 20 numeric answers agree with answers.py within tolerance.
- Hash the same at the start of the judged version and at the end; the set was edited during my first reading and I judged the new version.
