VERDICT: PASS
CONTENT-HASH: 5479add3843adb41

## Blocking
(none)

## Polish
- solutions.md (lines 32-195, many) — the source speed is still v_L (from Finnish "lähde"), while the listener's is now v_H (hearer). In English "L" reads as "listener", so the pair looks reversed; rename the source speed v_s (as the glossary does) when the English notation is next touched. Not blocking: L2-07 itself is now internally consistent.
- L2-09 solution: "the site linked by Prince" is opaque to an English reader (open since round 0).

## Checked
- The only change is L2-07: the student's wrong formula now reads f0·(v + v_H)/v instead of v_L.
- The symbol now matches the listener formula used in the moving-listener solution (L1/L2 "driver towards the siren": v_H, f0·(v + v_H)/v).
- The error is still diagnosed correctly: the student applied the moving-listener formula to a moving source. The correct f0·v/(v − v_s) gives 548 Hz, and 500·(370/340) = 544 Hz still matches the student's stated result.
- The solution's reasonableness check (44 Hz estimate against a 48 Hz rise) is unaffected.
- No other text, answer or tolerance changed, and the figures are the same as the passed version.
- The hash was run with --lang en at the start and the end: unchanged.
