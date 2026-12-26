VERDICT: PASS
CONTENT-HASH: 2b16e1f08caa3646

## Blocking
None.

## Polish
- inquiry.json:375 (siirto) — the deck moves at 0,50 Hz "kun sillalla juostaan tahdissa", but runners take about 2,5–3 steps a second, so the named cause does not fit. The answer is unaffected — drop the cause or name another, e.g. wind.

## Checked
- Full review: lesson.md, inquiry.json, exit-ticket.json, key concepts, sim.js. Hash the same at the start and the end.
- Script comparison with the Finnish version (hash 15bbabb5cff93a2f, science PASS): every number and formula in the lesson and inquiry.json is the same; the lesson figures' code is identical.
- Recomputed: example 0,60 s, 2,618 rad, 2,0 cm (degrees 0,18); siirto 3,804 cm (0,0877; −3,8); check 2 0,556 Hz (1,11; 0,185); check 3 0,800 s, 1,25 Hz, 0,378–0,482 m.
- Koe 1: d = 1,85 / 0,13 / 3,70 cm; Koe 2: N = 6 / 3, f = 1,25 / 0,625 Hz; own script and the running sim agree (Finnish slide page, same sim.js).
- Koe 3: best grid fit A = 8,5 cm, T = 2,20 s, d = 0,13 cm; peaks at 0,55, 2,75 and 4,95 s, so "kaksi täyttä ja vähän yli neljäsosa" is right.
- Changed code right: the readout compares the measured point and the model at the same instant (5,0 s: 8,3 and 8,4 cm); Alusta returns to t = 0. The changed button assertion follows the added button and is not a loosening.
- Changed definition right: T is the shortest time after which position and direction of motion repeat.
- x = A sin(2πt/T) is given with its condition (upward passage at t = 0, no damping) in theory, example, model box and tasks.
- Figures viewed: osat, kuvaaja, ympyra, sovitus; A, T and scales right. Option figures and tarkistus-kuvaaja were not rendered; only the task texts that use them were checked.
- One correct option in each choice; feedback right; no ω or later dynamics.
