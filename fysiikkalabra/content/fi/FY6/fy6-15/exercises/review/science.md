VERDICT: PASS
CONTENT-HASH: 5b1b42c72a396f14

## Blocking

## Polish
- solutions.md, L3-04 Vastaus — the answer to a), k ≈ 0,30 K/W, is no longer in the Vastaus step, only in the graph reading. — Add "a) k ≈ 0,30 K/W" before the current.
- exercises.json, L2-09 a) — (carried) "mitä vaaroja se nimeää" can be answered only from the notice itself.

## Checked
- Delta only: L1's principle, the fuse and body-current principle, L2-09 and L3-04.
- L3-04 recomputed: least-squares k = 0,2974 K/W, so the fitted line passes (100 W; 29,7 K). I_max = 20,503 A; the rise is 49,99 K at 20,5 A and 52,5 K at 21 A, so 20,5 A is on the safe side and 21 A was not.
- With k rounded to 0,30 K/W the current is 20,4 A, inside the 5 % tolerance.
- c) 30 K at 16 A, 74 K at 25 A. "Sopii tälle johdolle" rests on 16 A < 20,5 A and is more careful than the old claim.
- Fuse rating "kymmenen ampeerin suuruusluokkaa" fits 10 A and 16 A; 16 A is about 140 times the 115 mA body current, so "satoja kertoja" is right as an order.
- L2-09: the task now gives P = UI as its model instead of the power factor, which the course does not teach; the solution uses the same. 800 W : 230 V = 3,48 A.
- "Vaihtojännitettä" without the effective value matches the lesson's own wording.
- answers.py gives 20,503 and 3,478, as in exercises.json.
- Content hash the same at the start and the end.
