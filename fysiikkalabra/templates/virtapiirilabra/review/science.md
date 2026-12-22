VERDICT: PASS
CONTENT-HASH: ca71c4339184

## Blocking
None. The six items of the first round stay fixed, and the changes since 88539d8fb0 bring no physics error.

## Polish
- `model` item 5: the speed limits could be numbers. At normal speed the speed is constant below 50 mA, so parallel 500 Ω and 1 kΩ branches at 6 V look equal. The upper limit is about 4–5 A, or about 2–2,5 A at "nopea".

## Checked
- `p_load`, three rows tall: the circuit is one closed loop, the ammeter is in series and reads positive, and the voltmeter's probes are on the battery's two sides, before the ammeter. It reads E - Rs I in all 300 random draws; E and Rs always have one decimal.
- Picture and diagram of `p_load` at 1280 px: the red lead goes to the plus side, the plus signs and symbols are right, and the dots run from plus to minus outside the battery. Readings also checked at 390 px.
- The new lead routing only draws; the probes' points and the solver are unchanged.
- Real lamp's label on two lines: 1,5 V and 15,0 mA for 1,5 V / 100 Ω.
- `short_ideal` in fi and fi-easy now names the unequal source voltages exactly; "komponenttiriviltä" is only a wording change.
- `virtapiirilabra.test.js` passes (6974 checks). The changed line in `ui.test.js` compares the size of the current, which is right because the bottom ammeter is the other way round; that browser test was read, not run.
- Load curve with 6 V, 0,8 Ω: fit U = -0,800 V/A · I + 6,00 V, right.
