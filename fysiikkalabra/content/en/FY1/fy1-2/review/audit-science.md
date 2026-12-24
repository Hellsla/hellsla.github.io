VERDICT: PASS
CONTENT-HASH: 90339162d15eacd6

## Blocking
None.

## Polish
- inquiry.json:154 — Minor: "In the table 33.4 s, 334 s, 3340 s", but the recorded table shows 3336 at n = 9 (inquiry.js prints values ≥ 100 without decimals); same number at :98, :102, :106 and :236 — write "3336 s, about 3340 s" at least where the table is quoted.
- inquiry.json:62, :71, :236 — Minor: the text quotes 142.2 AU for 1 January 2026, but both the readout and the table show 142 — write 142 AU (the ratio 142 stands), or say that the unrounded model value is 142.2.
- exit-ticket.json:8 — Minor: 0.50 mm (two figures) ends as 500 µm, which by the lesson's own trailing-zero convention reads as three — add 5.0·10² µm.
- inquiry.json:69 — Minor: "About a day, that is tens of hours" for 19.7 h — "about 20 hours, almost a day" is more exact.

## Checked
- Packet read whole with the Read tool: lines 1–350, 351–750, 751–1150, 1151–1550 (last line).
- Every number of the text recomputed in one script with own formulas: Neptune 4.503·10⁹ km, 1.502·10⁴ s, 4.17 h; Mercury 193.1 s, 3.22 min; transfer 3.236 AU/a; Saturn 79 min.
- Voyager 2 model: all four table rows, 1 January 2026 (142.16 AU, 19.71 h) and 15 February 2026 (142.56 AU) agree; 119.0 AU is Burlaga's value; solar slowing about 0.08 km/s supports "about 0.1".
- Significant figures, prefixes, unit table, AU and light-year definitions, unit check of s = ct.
- Every option and feedback, mistake values, hints, model answers: one correct option each.
- sim.js: scale, light speed 86.3 px/s, d = d0 + v(t − t0), pace changes only the animation; limits stated.
- Experiments run in the built English preview: koe-1 gives 33.4, 334, 3336 s; koe-2 gives 142 AU, 19.7 h and 155 AU, 21.5 h.
- Figures 2–5 and both simulation captures viewed: numbers agree, "not to scale" said where needed.

## Scores
- 1 Physics and mathematical correctness: 4 — everything recomputes; the quoted model values differ from the displayed ones only in rounding.
- 6 (physics only): 5 — checks and feedback test the right physics, and model values are called model values.
