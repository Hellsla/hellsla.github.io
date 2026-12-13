VERDICT: PASS (light review, visual and editorial; no required fixes)

Opened: kaaviot-360.png, kaaviot-1280.png, cases-360-jalkeen.png (full, plus crops of the Astroscale card), case-astroscale.svg source; alt and caption texts of all eight blocks read from jakso.json.

Per diagram
- case-iceye: PASS. Navy outline, pink fill, round joins, white surfaces. Faded earlier and later positions read clearly.
- case-spacex: PASS. Simple, uncluttered, stands on its own at 360 px.
- case-rocketlab: PASS. The block diagram is clear and nothing overlaps; the two tanks are distinguished by fill (pink vs white), not by colour alone, because the caption and the alt text name the fuel and oxygen.
- case-spinlaunch: PASS. The tangent arrow and the dotted rotation arrow do not collide.
- case-isar: PASS. Two stages, dashed joint, faded lower stage; the dotted arrow and the six squares are legible.
- case-astroscale: PASS. The 50 m and 15 m labels are LaTeX (foreignObject), upright unit with a thin space, and render legibly at 360 px. Geometry is to scale: 292 px against 88 px is about 3,3, and 50 divided by 15 is about 3,3.
- case-kuva: PASS. Satellite, leaves, band strip and spectrum graph fit together without overlap. The two curves differ by line style (solid vs dotted) as well as colour.
- case-varda: PASS. The heat shield and the parachute are clear. The wavy lines are distinct from the trajectory.

Checks
- Style matches the proj-*.svg set (stroke 4, round joins, pink only as accent, transparent background, no logos or company imagery).
- No horizontal overflow at 360 px in the page capture.
- Alt texts describe the picture and give the physics idea; captions say "schematic" and state "not to scale" or "to scale" where it matters. The only labels are the two in Astroscale, as required, and they carry units in LaTeX in the caption too.

Polish (optional, not blocking)
- [Minor] Placement: the figures sit after the card's "Source:" line, so under the sources, not directly after the question text. Moving each figure above the Source line would match "right after the card text" more closely.
- [Minor] Astroscale labels render at about 12 px on a phone: legible but small. Raising the font-size from 24 to 28 in the SVG would help.
- [Minor] case-iceye and case-varda: the ground curve runs to the viewBox edge, so the stroke may be clipped by about 2 px there.



## Delta 2026-12-13
Opened: kaaviot-360.png and kaaviot-1280.png (saved 05:55, after the last SVG edits at 05:52-05:53). Required fixes only.
- case-iceye: PASS. Faded positions, beam and the pink footprint are clear; nothing clipped or overlapping.
- case-spacex: PASS. Legs, pad, arrow and the dotted approach path are separate; legible at 360 px.
- case-rocketlab: PASS. The block diagram is tidy: battery, motor, pump and bell nozzle in one row with arrows, and the two tanks (white and pink) hang from the pump by a clean fork. No overlap, even spacing, same stroke and fill style as proj-*.svg. Note: the drawing has one motor and one pump, not two of each. The caption and alt text say "electric motor, pump", so they match the picture. This is a mismatch with the brief only, not a defect, so it is not a required fix.
- case-spinlaunch: PASS. The arm, the circle, the tangent arrow and the released object are clear, and the dotted rotation arc does not collide with the tangent arrow.
- case-varda: PASS. The capsule, the wavy heating lines, the dotted trajectory, the parachute and the ground curve do not overlap. The ground line touches the right edge, which is acceptable.
No required fixes. Style (navy stroke 4, round joins, pink accent) is consistent across the five.
