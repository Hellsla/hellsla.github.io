VERDICT: PASS
CONTENT-HASH: 94a323e48f64b6a6

## Blocking

## Polish
- (carried over, not re-examined) assets/sims/fy4/fy4-3/sim.js:872 — on the frictionless surface with v0 = 1,0 m/s the run lasts 13 s (1 s push + 12 s), but the (t, v) graph stops at 6 s and the dot disappears while the box keeps moving. This was already so before the change and it misleads no one, but a student can wonder where the curve went — let `tmax` follow the run, or say so in `howto`.
- (carried over, not re-examined) assets/sims/fy4/fy4-3/sim.js:1095 — at 390 px the present-moment halo at t = 0 covers the "0" label on the graph axis (fy4-3-sim-390.png). This is a drawing detail only.
- (carried over, not re-examined) lesson.md:361 — "Moottorin voima 48 kN on tarkka arvo … eikä sitä tarvitse pyöristää": 96 kN has two significant figures, just like 48 kN, so the sentence about an exact value is not needed and sits uneasily with the guardrail on significant figures. A wording matter only.

## Checked
- inquiry.json, kertaus: a (t, x) curve bending upwards belongs to the chapter on acceleration (fy4-2, title checked); the reference is now right.
- lesson.md, plane: ΣF = 0 and only F1, F2 and Fv act horizontally, so these three cancel: 48 + 48 = 96 kN. The new sentence gives the reason, and agrees with the figure and its text.
- meta.json, new Pohjatiedot texts: right (velocity has magnitude and direction; an opposite vector has a minus sign).
- Only the delta was judged; the rest stands on the previous PASS. Hash the same at the start and the end.
