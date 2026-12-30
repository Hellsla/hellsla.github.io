VERDICT: PASS (no blocking findings; two optional polish items)

Deck: content/en/units/fy9-magnetismi-valo/kalvot.json

Blocking: none.

Checked
- Rod: e = 0.30 V, I = 0.50 A, F = 0.060 N; Fv = eI = 0.15 W.
- Cable: 230 V: 173.9 A, 15.1 kW (38 %); 20 kV: 2.0 A, 2.0 W.
- Directions: circle, electron (down), ring (attracted by receding magnet), rod current (counterclockwise) and force (left), prism and grating order.
- Formulas, conditions, figure labels, decimal points, translation against the Finnish deck; all 15 screenshots viewed.
- Simulation fy7-5 (spec, strings and start screenshot; not run): coil speed, flux density and turns are all adjustable; voltage is zero outside and fully inside the field. Title and notes match.

Polish (optional)
1. slide simulaatio, notes. The sim has two speed controls ("Speed of the coil" and the animation "Speed"); only the first changes the voltage.
   Current: "Change the speed, the magnetic flux density and the number of turns."
   Proposed: "Change the speed of the coil, the magnetic flux density and the number of turns."
2. kalvot_figures.json, rod-solved alt text. The unit text uses "anticlockwise".
   Current: "the induced current goes counterclockwise"
   Proposed: "the induced current goes anticlockwise"

Not a finding: the grating equation d sin(theta) = k lambda matches FY7 chapter 13 and this unit's sovella solutions; only the formula list in unit.md writes d sin(alpha) = n lambda. Keep the deck as it is.
