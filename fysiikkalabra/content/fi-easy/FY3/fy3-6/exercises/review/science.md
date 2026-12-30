VERDICT: PASS
CONTENT-HASH: 0b15d22c3af613dc

## Blocking
None.

## Polish
None.

## Checked
- Delta review: L2-05 and the unit correction in L2-07 (copper in water) judged with their tasks; the rest rests on the previous PASS. The packet lists the text changes without content, so they were read from git.
- L2-05: 14.2 K / 300 s = 0.04733 K/s; c = 100 / (0.50 · 0.04733) = 4225 J/(kg·K), answer 4200. A least-squares line through the six new points gives 4234, inside the 3 % tolerance.
- L2-05 table against the line: 22.84, 25.68, 28.52, 31.36 °C; every reading is within 0.1 K.
- L2-05 energy check: 29 749 J of 30 000 J, difference 0.8 %. c is now slightly above 4190, the direction heat losses give, so it agrees with part c).
- L2-07: the numerator 49 600 (J/K)·°C is the right unit (not J); 49 600 / 2172 = 22.84 °C.
- No old value (34.5, 14.5, 4138, 4100) is left in the set. answers.py run: every key is inside its tolerance.
- Captures not opened (no figure changed). Hash the same at the start and the end.
