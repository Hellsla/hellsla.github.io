VERDICT: PASS
CONTENT-HASH: cc073f7d098e126a

## Blocking
(none)

## Polish
- assets/sims/fy1/fy1-6/sim.js:37 — Tauko now rounds the time to a tenth, but the slider keeps the last floored half second: paused at t = 2,0 s, the readout says 2,0 s while the thumb stands at 1,5. By the code, a pause that rounds up to a locked t (2,96 → 3,0 s in Koe 2) would also be refused by Kirjaa although t reads 3,0 s — set `sl.value(Math.floor(tau * 2 + 1e-9) / 2)` after the rounding.
- inquiry.json, "check-1" — the falling-line option is wrong only because v is counted downward; with up as positive, v falls from zero along a straight line. The figure starts at 40 m/s, so one answer stays correct — say "nopeus alaspäin" in the prompt.
- inquiry.json, "johtopaatos" model answer — the last sentence names only experiments 1 and 2 as model values — say "Kaikki luvut ovat simulaation mallin arvoja" first.

## Checked
- Recomputed in one script, all agree: retrieval 1,08 m/s, example 14,715 m/s = 52,97 km/h, Koe 1 9,81 m/s², siirto 11,1 m/s, check-2 3,058 s, exit ticket 4,86 and 29,4 m/s, ratio 6,06; the listed mistake values match their feedback.
- Air model by independent RK4 integration of dv/dt = g − (K/m)v²: 9,54 m/s (1 kg, 1,0 s), 13,8 (1,5 s), 27,5 (4,0 s), 10,5 (0,1 kg), 37,5 (10 kg); the simulation gives the same 4,0 s values, and the avoin-1 deviations 3, 6 and 4 % are right.
- Koe 1–3 run in the browser: initial states, locked quantities and recorded rows are right; only the intended parameter varies.
- The changed pause: stopped on 2,0 s, v = 19,62 m/s and v : t = 9,81; the locked replay in Koe 2 and 3 ends at its set time, and a row at another time is refused.
- Data task: least-squares slope through the origin 9,78 m/s², deviations at most 0,043 m/s; answer 9,8 and its uncertainty hold.
- Figures: fall distances 4,9, 19,6 and 44,1 m, equal heights and arrows for both masses, and the (t, v) slope triangle are right.
- Conditions (from rest, no air resistance; same shape, size and speed for the mass comparison in air) are stated where used.
- Choices: one correct option each, feedback physics right; scope stays at v = gt without forces.
- Hash unchanged at the end.
