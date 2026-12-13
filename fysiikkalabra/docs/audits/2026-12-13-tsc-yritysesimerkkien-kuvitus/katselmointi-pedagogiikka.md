VERDICT: FAIL
Pedagogy review of 8 case diagrams (light review; contact sheets 360 and 1280 px, SVG source of case-varda read).

Blocking (1):
- case-varda: the heat shield does not face the airflow. The capsule is rotate(40), so its shield (local +y) points down-left, while the dotted path runs down-right. The hot-air wavy lines are drawn on that same down-left side. A student sees the shield and the hot air at the side or rear of the motion, which teaches the wrong orientation for the card's question (why a heat shield is needed). Fix: rotate the capsule about -65 deg so the shield and the wavy lines point along the path (down-right, forward). The caption "first the heat shield faces the hot air" is right once this is fixed. The alt text must then say "the shield faces the direction of motion".

Per diagram:
- case-iceye: PASS. The repeated positions on one orbit line looking at one patch show the approach, pass and recede that the Doppler question needs. The velocity arrow is clear. Alt and caption are honest (schematic).
- case-spacex: PASS. Correct and not misleading, but it does not help question (a), which is about m_f and the rocket equation. Optional, not required: a small "propellant kept for landing" label inside the stage.
- case-rocketlab: PASS. The block diagram (battery -> motor -> pump -> engine, tanks) supports the energy and battery-mass parts well. Pink is not the only cue, because the symbols differ. Readable at 360 px.
- case-spinlaunch: PASS. The circle, arm and tangent release show the right idea (straight line along the tangent, not outward). The caption says it is not the real machine. No acceleration arrow, which is acceptable because the question asks for a calculation.
- case-isar: PASS. Staging plus a sideways satellite arc suits "a launcher mostly gives sideways speed". It is generic and says so. It does not show the energy comparison, which is fine.
- case-astroscale: PASS. 50 m and 15 m are drawn 3.3:1, which is in scale as the caption claims. The labels are legible. The spacecraft sizes are schematic, and the caption says so.
- case-kuva (hyperspectral): PASS. Light split into bands, with two leaves giving two curves, matches part 1. Polish only: the small graph has no axis labels and is tiny at 360 px (the alt does not name the axes either). Add "wavelength" and "reflected light" labels or mention them in the alt.
- case-varda: FAIL, see Blocking.

No company images or logos in any diagram. Alt texts describe the picture without giving answers.



## Delta 2026-12-13
Checked from the current SVG sources (rendered separately; the contact sheets kaaviot-360/1280.png are older than the last rocketlab edit and show its previous layout) and the alt/caption in jakso.json.
- case-varda: PASS. Capsule is now rotate(-60): shield and hot-air wavy lines point down-right, along the dotted path. Alt ("shield facing the direction of travel", "wavy lines in front of the shield") and caption now match. No new misconception.
- case-iceye: PASS. Repeated positions, one patch; alt and caption honest (caption notes the beam really points sideways).
- case-spacex: PASS. Upright stage, legs, pad, downward arrow; alt matches. Optional: a "kept propellant" cue for part (a).
- case-spinlaunch: PASS. Counterclockwise arc, object at the right rim, tangent arrow upward: direction consistent. Caption says it is not the real machine.
- case-rocketlab: PASS. Two motors, two pumps, two tanks, readable and matching the alt. Polish only: tank colours (white vs pink) separate fuel and oxygen with no label or legend, and the alt does not say which is which. Say so in the alt, or make both tanks the same.
- case-kuva (alt): PASS. Alt now matches the picture (five lines, five bands, two curves). Polish still open: the small graph has no axis labels and the alt does not name the axes.
Required fixes: none.
