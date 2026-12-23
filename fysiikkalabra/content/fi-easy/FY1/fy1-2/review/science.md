VERDICT: PASS
CONTENT-HASH: 964dc23168f0ac56

## Blocking

## Polish
- inquiry.json `simulaatio.howto` (sim.js:961): the mouse wheel now scrolls the picture only when the canvas has focus, but the text still says "hiiren pyörällä" without a condition. Fix: "hiiren pyörällä (napsauta ensin kuvaa)".
- inquiry.json `siirto` solution and hint 3: the rounded numbers shown, 4,842·10⁸ : 1,496·10⁸, give 3,237; the unrounded product gives 3,236. The answer is right and the tolerance accepts both. Fix: show 4,8416·10⁸ km, or say that the unrounded value is used.
- sim.js:993–997: at the Sun the slider label says "d = 10^6,00 km" while the readout says d = 0 km. Fix: show "d < 10^6 km" below the slider's range. The experiments start at n = 7 and are not affected.
- exit-ticket.json item 2: 0,50 mm = 500 µm hides the two significant figures. By the lesson's own advice 5,0·10² µm shows them.

## Checked
- Sim diff since the last pass: one line, the wheel handler's focus condition. Model, constants, simState keys and adapter are unchanged.
- Sim run in the browser (fi-easy preview, same sim.js): n = 7, 8, 9 give 0,0668/0,668/6,68 AU and 33,4/334/3336 s; 1.1.2026 gives 142,16 AU and 19,71 h. The light pulse moves at 299 792,458 km/s at all three paces. The wheel does nothing unfocused and scrolls after a click.
- The assertion change in the simulation tests was not opened (outside the packet); the behaviour above was tested directly instead.
- One script recomputed the Voyager table, 15.2.2026 (142,6 AU), 499 s = 8,32 min, 7,2 AU per light-hour, 1212 AU per light-week, 63 241 AU per light-year, the worked example, siirto, Merkurius, Saturnus and all mistake values: they agree.
- Changed voyager-malli option: still the only correct one; its limits are now in the feedback, and the comparison with JPL's distance from Earth is stated correctly.
- Quantity figure: labels stand 38,7 units per cm, matching the new "noin 39".
- Every choice has exactly one correct option; distractor feedback is right; koe-1 and koe-2 isolate their varied parameter.
- Theory: SI table, prefixes, significant figures, dimensional check and light-year are correct and agree with the summary. Model limits are stated.
- The hash was the same at the start and at the end.
