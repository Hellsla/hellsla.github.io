VERDICT: PASS
CONTENT-HASH: 149b06e5f10ef5a0

## Blocking
None.

## Polish
- unit.md:104 "250 000 times thinner than the air": write "has about 250 000 times fewer ions per cubic metre than the air in your classroom has molecules".
- inquiry.json:104, plasma-sort feedback ("air at 110 km during a bright aurora") answers prediction 1 before its reveal (after commitment). Replace that feedback with "The thin upper air is partly ionised during an aurora: there are free electrons and ions, and the layer conducts currents."
- inquiry.json compare model sets ITER's ions against the Sun's total particles; add "(ions and electrons)" after "10^32 particles".
- teacher.md:16: the estimate is circular, since n = 1.2e32 was computed from the published pressure. Delete "and compare with the published ..." or say that it only checks the rearrangement.
- French "une aurore boréale": "a northern light (aurora)" is odd English; use "an aurora (the northern lights)".
- Theory sections are about 730 words; the pilot guide asks for at most about 500.

## Checked
This was a full review. After it, the changes on claude/fy14-taysluku were checked: teacher.md lines 8 and 20 now match the headline task (the earlier blocking finding is closed); the check-explain model says "fewer ions than air has molecules" (ratio 2.5e5, correct); the sorting task asks "plasma or not" with the option "not a plasma", all seven answers consistent, seen at 390 px after a rebuild. Read in full: unit.json, unit.md, inquiry.json, teacher.md, review/developer.md, figures.py. Looked at the hero, ionisation and pressure figures and the 390 px page (no page errors, no KaTeX errors, no sideways scroll). Recomputed: p = 4.14e5 Pa and ratio 4.09; Sun/ITER pressure 6.4e10; n(Sun core) 1.22e32; n(air) 2.5e25; ratio 2.5e5; tau_E = 2.0 s and both listed mistakes; deuteron path in 2 s; ITER 0.6 MW/m^3.

Not checked: Component code of match.js, say.js and order.js (their data was read in each unit).  Sources and dates on the web; French audio; the photographs' content at full size; 1280 px layout; feedback mechanics (not clicked).
