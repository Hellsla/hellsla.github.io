# Science review: fy9-lampo kalvot.json (English)

VERDICT: one fix needed (teacher notes of the simulation slide); all slide physics, numbers and figures PASS.

## Recomputed
| Quantity | Own value | Deck |
|---|---|---|
| Q (kettle) = 4190*1.2*92 | 462.6 kJ | - |
| efficiency = Q/(2000*260) | 0.8896 | 89 %, 0.890 |
| vaporised mass (60 s) | 47.23 g (47.26 g with 0.890) | 47 g |
| mixing 0.30 kg 20 C + 0.10 kg 80 C | 35 C | 35 C |
| plain average | 50 C | 50 C |
| water 100 -> about 34 C | about 277 kJ/kg, against r = 2260 kJ/kg | "far more" is right |

## Checked
- All 15 slides against the Finnish deck, the English unit, the guardrails and the rendered screenshots. No meaning changed.
- Decimal points and units right on slides and in figures. s, r and theta agree with the English unit.
- Heating-curve slopes: ice/water about 2, matching c = 2100 and 4190.
- Heat, vaporisation, hole and mixing slides: conditions stated; exactly one right option on the prediction slide.
- Simulation fy3-7: heats ice at -20 C to steam at 130 C, so the title and "Heat from ice to steam" match.
  It has only Heat, Reset, Mass, Power and Speed. No pause: Reset returns to t = 0, sliders are locked while heating,
  and the deck's simulation page adds no pause (read from sim.js, simu.js and oppituntikalvot.py; not clicked through).
  Real-time melting plateau: default 0.50 kg, 1000 W, normal = 2.8 s; 1.00 kg, 500 W, slow = 22 s (whole run 208 s;
  Speed can be changed during the run).

## Findings
1. SHOULD FIX, slide `simulaatio`, notes (the Finnish notes have the same fault)
   - current: Heat from ice to steam. Stop during melting and ask why the temperature stays the same.
   - proposed: Heat from ice to steam. There is no pause: set the mass to 1.00 kg, the power to 500 W and the speed to slow, and melting lasts about 20 s. Ask during it why the temperature stays the same.
2. OPTIONAL (wording), slide `ennuste`
   - current: Then the water formed still cools.
   - proposed: The water formed then cools as well.
