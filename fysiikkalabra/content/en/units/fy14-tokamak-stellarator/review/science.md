VERDICT: PASS
CONTENT-HASH: dad2c1afe31f229d

## Blocking
None.

## Polish
- `pulse-data`: the table now gives ITER's pulse as 400-600 s and the text below says "ITER's planned pulse is inductive", but unit.md (section on pulses) says the solenoid drives 15 MA for about 300 to 500 s. The two do not quite fit. "ITER's planned pulse is mainly inductive" removes the mismatch.
- unit.md, the WEST sentence: the release gives 2 MW of heating but does not say how the current was driven in December 2026. The text only implies it, so it may stay.
- `unit.json`, source title (teacher view only): "sets a new world record: 2,322 s ..., 4.6 GJ injected" ties the world record to the duration. CEA's world record is the injected energy. Better: "CEA's WEST tokamak sets a new world record (4.6 GJ injected; 2,322 s plasma, 10 December 2026)".

## Checked
- Delta review of commit 902f2b15 (WEST record, ITER figures). Changed: the ITER row of `pulse-data`, the model answer of `check-explain`, one sentence in unit.md, teacher.md and a source.
- CEA release of 11 December 2026: 2,322 s on 10 December 2026, nearly 75 % longer than WEST's February 2025 record; 4.6 GJ injected at 2 MW, "a new world record for the total energy injected into a tokamak plasma". It does not call the duration a world record.
- 2322 / 60 = 38.7 min ("about 39"): right. unit.md claims no world record.
- `pulse-data` answer recomputed: 1337 / 390 = 3.43; mistakes 0.292 and 947 right. The question names "WEST's plasma of 2025", so it still holds; the ITER row is not used in it.
- The remaining 1337 s and "22-minute record of 2025" are all dated and stay true.
- ITER 400-600 s and deuterium-tritium operation in 2039: agree with en.wikipedia.org (ITER) and fy14-plasma. The earlier Polish items B9 and B10 are resolved. iter.org was not opened.
