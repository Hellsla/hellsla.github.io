VERDICT: PASS
CONTENT-HASH: f4e44e7a088bc1db

## Blocking

## Polish
- `lessons/FY5/fy5-17/answers.py:43` — the comment names only echoes B 50 µs and C 90 µs, but the task now uses A (20 µs) and C — name A too.

## Checked
- Delta: the packet's diff was judged in the context of its two tasks and solutions; the rest of the set was not reviewed again.
- L3-02 recomputed: 55.17 µs in fat, 24.83 µs in muscle, thickness 1.961 cm; key 1.96, solution and answers.py agree.
- L3-02 window 1.92–2.00 cm: the wrong ways give 2.06 (mean speed), 2.16 (1540 m/s) and 2.32 cm (all muscle), all rejected. The earlier Blocking item is resolved.
- L3-02 reasonableness: depth 4.0 + 1.96 = 5.96 cm against 6.16 cm (1540 m/s) and 6.32 cm (all muscle); 2 mm too much is right. The solution explains why three figures are shown although 4.0 cm has two.
- L2-09 recomputed: echoes at 20 and 90 µs, difference 70 µs, 1540 m/s · 70 µs / 2 = 5.39 cm; the mistake value without halving is 10.78 cm; the depth of C alone (6.93 cm) is rejected.
- L2-09 depths in the check: A 1.54 cm, C 6.93 cm, difference 5.39 cm.
- Figure code `a_scan`: echoes drawn at 20, 50 and 90 µs on a 5 µs grid, so both times can be read. The rendered figure was not opened.
- Hash the same at the start and the end.
