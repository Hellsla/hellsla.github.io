VERDICT: PASS
CONTENT-HASH: 95bd24f62724e367

Delta review: 7 new mistake entries. Scope: only the new `mistakes` entries (B 593) in fi, en and fi-easy. The rest of the bank, and the Polish items of earlier rounds, were not judged again.

## Blocking
None.

## Polish
None.

## Checked
I recomputed every wrong value from the task text in Python:
- p-8, 0,008333: 5,0 s / 600 J = 0,008333, the inverted division. "Energy converted in one second" is the right meaning of power.
- p-13, 9 000 000: 2,5 · 3,6·10⁶ J. The value is correct in joules, as the feedback says.
- p-22, 0,5: 2,0 kW · 0,25 h = 0,50 kWh. p-22, 1 800 000: 2000 W · 900 s in joules.
- p-23, 2 700 000: 0,75 · 3,6·10⁶ J in joules.
- p-28, 1472: 200 · 9,81 · 15 / 20 = 1471,5 W. p-28, 0,15: 200 · 15 / 20 = 150, so 0,15 after the kilo conversion, with g missing. At constant speed the lifting force equals the weight, so the feedback is right.

The values are the same in all three languages, and the feedback says the same thing in each. No feedback states the answer. An entry applies within the task's own tolerance (templates/inquiry.js part 4), so normally rounded forms of these values match too. The content hash was the same at the start and at the end.
