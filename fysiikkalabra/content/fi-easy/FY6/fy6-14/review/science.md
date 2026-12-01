VERDICT: PASS
CONTENT-HASH: b48295537ade458b

## Blocking
None.

## Polish
None.

## Checked
- Delta: koe-4 ("kynnysjännite eri komponenteilla") lost `"optional": true` and is now on the core path. Nothing else in inquiry.json changed; the two figure webps and the lesson.md figures are teacher-approved and need no science check.
- koe-4 setup: U = 5,0 V, R = 330 Ω, forward bias and the LED circuit are locked, and only `komponentti` varies, so the varied parameter is isolated. The measured keys `UD` and `I` come from the sim's `ledPoint`.
- Recomputed with the sim's diode model (bisection on U = U_D + RI): Si 0,71 V and 13,0 mA, red 1,90 V and 9,4 mA, blue 2,87 V and 6,4 mA. All are under the 20 mA LED limit, so there is no overload warning, and the order of the threshold voltages matches the glossary (Si about 0,6–0,7 V, LEDs about 1,8–3,3 V).
- `min` 3 equals the three components, so the experiment can be completed.
- No `after` gate points to koe-4 (the predictions gate on koe-1 and koe-3), so making it core changes no gating.
- Hash checked at start and end: b48295537ade458b both times.
