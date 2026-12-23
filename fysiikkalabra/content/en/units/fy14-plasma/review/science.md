VERDICT: PASS
CONTENT-HASH: 8a40c16d69a40b5e

## Blocking
None.

## Polish
- unit.md, *Common misconception*: the paragraph calls "more power than the Sun's core" wrong but then gives only power per cubic metre, where ITER is about 2000 times higher. One clause with the total power (500 MW against $3.8 \cdot 10^{26}$ W) would close the argument. Not changed by this delta.
- Outside the delta: `check-explain` still concludes "little energy per cubic metre" from a pressure four times that of air (audit B15, open).

## Checked
- Delta since f811d9ee: feedback of `pred-aurora` and `check-3`, one sentence in unit.md.
- Reflected sunlight keeps the Sun's continuous spectrum (its absorption lines are a fair omission), whereas the aurora has emission lines (557.7 nm and red, oxygen). The wrong "day side" reason is gone; this agrees with unit.md, the other feedback and teacher.md.
- `check-3`: "they do not make it happen" is right, and the unsupported claim about observing sites is gone. The correct option is unchanged and still the only one.
- "It shines so brightly because it is enormous": right with about 280 W per cubic metre. ITER: 500 MW / 830 m^3 = 0.60 MW per cubic metre.
- Merge delta (3f43e997) against the version passed above (f0c5453b8e943236): only "your notes" became "your notebook" in the reflection line of one inquiry.json prompt; no physics, number, option or answer changes.
