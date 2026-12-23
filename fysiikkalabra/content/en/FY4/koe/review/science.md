VERDICT: PASS
CONTENT-HASH: cd443cee85f4d7ee

## Blocking

## Polish
- tasks.json, intro — it now asks for an assessment of reasonableness, but no criterion in k2–k7 gives a point for it — say that it is not marked separately, or leave as is.
- solutions.md:450 (k7 b, carried over) — a small speed at the end is not in itself why the acceleration is small — say that the force of the foam is small at the start and the end.
- solutions.md k7 d (carried over, not re-examined) — F in the work principle is the net stopping force, in c the force of the helmet — say so.

## Checked
- k6 c, tolerance 0.07: own trapezium sum gives 2.462 m/s; the window 2.29–2.63 m/s holds the accepted 2.3–2.6 m/s (deviations 6.5 % and 5.7 %; the old 0.06 left 2.3 out).
- k6 d, tolerance 0.13: h = v²/(2g) = 0.309 m; 2.3–2.6 m/s gives 0.2696–0.3445 m, inside the window 0.269–0.349 m (the old 0.1 left both ends out).
- k7 d, tolerance 0.06: 2.4 · 950 = 2280 m/s²; the window 2143–2417 m/s² holds the accepted 2200–2400 m/s² (the old 0.05 left 2400 out) and stays below the limit 2450 m/s², so no accepted value changes the conclusion.
- Intro: every calculation part has a reasonableness line in its model solution.
- k3 d, answer: "The truck slows down faster than the crate" is right: 5.0 m/s² against 0.30 · 9.81 = 2.94 m/s². "points" for "p" changes no value.
- Delta only: the content hash of commit c6e8d1d572 is e47df0061318ac01, the version passed before, so its diff to the present files is the whole change. answers.py and figures.py are unchanged; the rest stands on that PASS and captures were not opened.
- practice.py check: OK in the packet. Hash the same at the start and the end.
