VERDICT: FAIL
CONTENT-HASH: c270b1ad943bbefd

## Blocking
1. **B** `assets/units/fy14/data/facilities.json`, WEST, `achievements`: "Longest plasma: 38 min 42 s (2,322 s) on 10 December 2026, with 4.6 GJ of energy injected, a world record for a tokamak; before that 22 min 17 s on 12 February 2025". The line opens with the duration and returns to it after "a world record for a tokamak; before that", so students read the duration as the world record. CEA claims a world record only for the injected energy and calls the duration an improvement on WEST's own record. The panel's only source (Wikipedia, WEST) also has neither 2,322 s nor 4.6 GJ. Fix: "WEST's longest plasma: 38 min 42 s (2,322 s) on 10 December 2026; its previous best was 22 min 17 s on 12 February 2025" and a separate item "World record for the energy injected into a tokamak plasma: 4.6 GJ (10 December 2026)", and add the CEA release to the entry's `sources`.

## Polish
None.

## Checked
- Delta review of commit 902f2b15 (WEST record, ITER figures). Changed: one line of the WEST entry in facilities.json.
- CEA release of 11 December 2026: 2,322 s on 10 December 2026, nearly 75 % longer than WEST's February 2025 record; 4.6 GJ injected at 2 MW, "a new world record for the total energy injected into a tokamak plasma". It does not call the duration a world record.
- Recomputed: 2322 s = 38 min 42 s; 1337 s = 22 min 17 s; 2 MW x 2322 s = 4.64 GJ. The numbers are right.
- `importance` ("the longest for any tokamak at the time", 2025) stays true. The LHD entry (48-54 minutes, any magnetic device) does not conflict with a record limited to tokamaks.
- No task answer uses the WEST durations, and the entry's status, country and years are unchanged.
