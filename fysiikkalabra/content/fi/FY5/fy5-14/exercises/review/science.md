VERDICT: PASS
CONTENT-HASH: 9a91d23fe497b65c

## Blocking

## Polish
- solutions.md (L2-09) — the difference is given as 1,44 cm, but three-figure data (343 m/s, 432 Hz, 440 Hz) support about 1,4 cm after the subtraction; the reason given concerns only the wavelengths — add why the third figure is shown, or answer 1,4 cm. The check accepts 1,4 either way.
- solutions.md (L3-02) — a string at 436 Hz tightened past 440 Hz to 446 Hz would also give 6 Hz; uniqueness rests on "hieman" — add one sentence saying so.
- exercises.json (L1-11) — 0,17 m "eli kymmeniä senttimetrejä" — "eli noin 17 cm".
- exercises.json (L2-05) — the key is 30,4, the solution's answer "noin 30 m/s" — use one precision.
- answers.py:39 — the comment "lower fork 523 Hz -> higher 527 Hz" contradicts the task (519 Hz) — delete it.

## Checked
- Delta: the packet's diff was judged in the context of its tasks and solutions; the rest of the set was not reviewed again.
- L2-01: 262 − 15/5,0 = 259 Hz; `exact` now rejects 262 Hz (the fork's own frequency) and 265 Hz.
- L3-02: 440 + 4 = 444 Hz; `exact` now rejects 436 Hz and 440 Hz.
- L2-09 recomputed: 0,79398 m − 0,77955 m = 0,01444 m = 1,44 cm; window 1,397–1,483 cm takes both 1,4 and 1,44; answers.py computes the same quantity.
- L1-01: 0,2 s / 0,505 s = 0,40, so hand timing would be uncertain by about 40 %; agrees with the guardrail on hand timing.
- All four earlier Blocking items are resolved.
- Hash the same at the start and the end.
