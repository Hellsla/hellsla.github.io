VERDICT: PASS
CONTENT-HASH: 0b05b6f5c877

## Blocking
None. The six items of the first round stay fixed, and the latest changes (rheostat place, lead drawing, one fi wording) bring no physics error.

## Polish
- `model` item 5: the speed limits could be numbers. At normal speed the speed is constant below 50 mA, so parallel 500 Ω and 1 kΩ branches at 6 V look equal. The upper limit is about 4–5 A, or about 2–2,5 A at "nopea".

## Checked
- `p_load` with the rheostat one step lower and a wire in its old place: still one closed loop in series. In the browser at 390 and 1280 px the readings are positive and agree with E = I(R + Rs + R_A). The voltmeter reads E - Rs I in all 300 random draws; E and Rs always have one decimal.
- The new lead condition only chooses the drawn path; the sockets, the probes' points and the solver are unchanged (judged from the code, no new screenshot).
- "ylärivillä" (fi how-to) is only a wording change.
- `virtapiirilabra.test.js` passes (6974 checks). `ui.test.js` follows the rheostat's new place; it was read, not run.
