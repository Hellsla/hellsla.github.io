VERDICT: PASS
CONTENT-HASH: 1d0786386b67f3ca

Delta review of s1 c (limiting angle rounded up, answer key, hint, rubric line) and the tolerance of s7 c (plain Finnish); the rest not re-judged.

## Blocking
None.

## Polish
- s7 c starts from the air resistance 623.25 N of part b, but its "Annettu" line does not say so, so it still shows an answer field; a correct method from a wrong b is marked wrong. Proposal: add ("fy9-voimat-s7", "c") to LONG_CHECK_SKIP in scripts/practice.py (outside this unit's hash).

## Checked
- s1 c recomputed: mg sin 14° = 664.5 N < 0.35 · mg cos 14° = 932.8 N; arctan 0.35 = 19.29°. tan 19° = 0.344 < 0.35, so at 19° the boat does stay and rounding up to 20° is right. Answer, hint and rubric line agree; no "about 19°" is left as an answer.
- s1 c field (key 19.65, the shown 20° gives ±0.5°): 19.29, 19.3 and 20 accepted; 19 "close", 21 wrong. 19.2 is still accepted, which is harmless.
- s7 c recomputed: F_v = 75 · 9.81 − 75 · 1.5 = 623.25 N, v = 44.5 · √(735.75/623.25) = 48.35 m/s. 48, 48.35, 48.4 and 49 accepted; 47.3 (the graph's speed at 12 s, not the terminal speed) and 50 "close".
- Every changed plain Finnish sentence was read against the Finnish: same claims, conditions and numbers (numbers of solutions and tasks also compared by script).
