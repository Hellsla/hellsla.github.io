VERDICT: PASS
CONTENT-HASH: d4e8419784bdfea1
SCOPE: delta added-exercise from 373c11433541bcc7 base 9c37f44451b9

## Blocking
None.

## Polish
None.

## Checked
- L2-09 conditions: wide plates, small ball, far from the edges, and "ei juuri muutu"; the claim holds under what the task states.
- L2-09 mechanism checked by summing Coulomb forces over a charged disc (radius 100 units): at distances 4, 2, 1 and 0,5 the total is 0,96, 0,98, 0,99 and 0,995 of the infinite-plate value, while the share from the nearest charges (within 1 unit) grows from 3 % to 55 % and ever fewer charges act close to the normal. This is the balance the right option and the solution describe.
- L2-09 options: exactly one is right. Each wide plate's force is itself nearly independent of distance, so the "one grows, the other shrinks" option is wrong and its feedback right; the feedback on direction against magnitude and on the far charges is right.
- L2-09 solution: explains near and far, applies the same reasoning to the negative plate, and agrees with the lesson's Yleinen virhekäsitys.
- The task is multiple choice, so answers.py rightly has no number for it; it runs without error.
- Only the added exercise was judged; the rest stands on the previous PASS.
