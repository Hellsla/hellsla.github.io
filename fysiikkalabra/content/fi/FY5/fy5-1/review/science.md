VERDICT: PASS
CONTENT-HASH: b89d7cdb2f91c1b7

## Blocking

## Polish
- content/fi/FY5/fy5-1/inquiry.json:321 — "Lauseke $Fd\cos\alpha$ vastaisi voiman varren suuntaista komponenttia" sounds as if the expression (a moment) were the component — for example "$F\cos\alpha$ on voiman varren suuntainen komponentti, joka ei kierrä mutteria" (carried over, not part of this diff).

## Checked
- Judged only the diff: one sentence in the simulation's Mallin oletukset.
- The new wording is right and settles the earlier remark. Between 0° and 180° sin α > 0, so r = d sin α > 0 and the force turns the nut counterclockwise. At 0° and 180° the line of action passes through the axis, so r = 0 and M = 0.
- It agrees with sim.js (r = d · sin α, M = F · r, the force turned counterclockwise from the handle), with the theory section and with the Tiivistelmä.
- It agrees with the `calc` box beside it (r = d sin α, M = Fr).
- The hash was the same at the start and the end.
