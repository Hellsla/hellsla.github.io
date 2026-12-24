VERDICT: PASS
CONTENT-HASH: ce116d3edd01ae65

## Blocking

## Polish
- solutions.md:77 (L2-03) — the figure comes without a sentence of its own — add before it: "Kuvassa pulssi 2 lähtee, kun pulssin 1 kaiku syvimmästä kohdasta on palannut."
- solutions.md:179 (L2-06) — 5914 : 4 = 1478,5, but 1478,6 is printed (from unrounded values) — print 1478,5 or say that unrounded values were used. The answer 1480 m/s is unaffected.

## Checked
- Full review: the whole packet was read, not only the changed figure.
- All 19 numeric answers recomputed from the task data in one script with own formulas; every one is within its tolerance.
- New figure pulssit (L2-03), rendered from figures.py: t = 2 · 0,20 m / 1540 m/s = 259,7 µs ≈ 260 µs, second echo at 520 µs; the time axis is even and echo 1 arrives just before pulse 2 leaves.
- The figure agrees with the solution: n = v/(2d) = 3850 per second, rounded down to 3,8 kHz because it is an upper limit.
- Echo tasks use d = vt/2 with the two-way path (L2-05 3,87 cm, L2-09 5,39 cm, L3-02 1,96 cm).
- S–P tasks: L2-01 168 km, L2-04 20 s, L2-10 11,9 s from d(1/v_S − 1/v_P).
- Tsunami tasks: L1-05 22 m/s, L3-03 10 km with the period kept, L3-05 57 min.
- L3-04: the epicentre lies 42 km from the line between the stations.
- Choice items: one right option each, the feedback's physics is right.
- Hash the same at the start and the end.
