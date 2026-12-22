VERDICT: PASS
CONTENT-HASH: 910d1a99719b05ca

## Blocking
None.

## Polish
- unit.md, the WEST sentence: the release gives 2 MW of heating but does not say how the current was driven in December 2026. The text only implies it, so it may stay.

## Checked
- Delta review of commit 902f2b15 (WEST record, ITER figures). Changed: the ITER row of `pulse-data`, the model answer of `check-explain`, one sentence in unit.md, teacher.md and a source.
- CEA release of 11 December 2026: 2,322 s on 10 December 2026, nearly 75 % longer than WEST's February 2025 record; 4.6 GJ injected at 2 MW, "a new world record for the total energy injected into a tokamak plasma". It does not call the duration a world record.
- 2322 / 60 = 38.7 min ("about 39"): right. unit.md claims no world record.
- `pulse-data` answer recomputed: 1337 / 390 = 3.43; mistakes 0.292 and 947 right. The question names "WEST's plasma of 2025", so it still holds; the ITER row is not used in it.
- The remaining 1337 s and "22-minute record of 2025" are all dated and stay true.
- ITER 400-600 s and deuterium-tritium operation in 2039: agree with en.wikipedia.org (ITER) and fy14-plasma. The earlier Polish items B9 and B10 are resolved. iter.org was not opened.
- Fix review (working tree after commit 2206b2a3): `pulse-data` now says "mainly inductive", which fits the solenoid's 300-500 s and the planned 400-600 s; no answer changes. `unit.json` source title now ties the world record to the 4.6 GJ, not to the duration, as CEA's release does (page opened again). The earlier Polish items on both are resolved.
- Merge delta (3f43e997) against the version passed above (fa3f3af3260422af): only "your notes" became "your notebook" in the reflection line of one inquiry.json prompt; no physics, number, option or answer changes.
