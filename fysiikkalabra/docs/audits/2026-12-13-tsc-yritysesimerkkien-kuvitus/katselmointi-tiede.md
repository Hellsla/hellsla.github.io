# Science review (light): TSC company case diagrams, 2026-12-13

Overall: FAIL (5 of 8 diagrams need a fix). I checked each SVG's coordinates, its alt text and its caption against the card.

**case-iceye: FAIL (B).** The positions are not symmetric. The faded satellites sit at x≈80 and x≈370, the middle one at x≈225, and the patch at x=300. So the solid beam slants forward and the middle position is not abeam of the patch. In this along-track side view, a side-looking beam cannot be shown: it points out of the drawing plane. As drawn, the beams look like forward and backward squint, and the closest approach (zero Doppler, card question (a)) falls under no drawn position.
Fix: put the patch under the middle position (x≈225) with the faded copies symmetric about it. Add to the alt/caption that the beam actually points to the side of the track, out of the drawing. Or draw an end view: beam off nadir to one side of the ground track.

**case-spacex: FAIL (A).** The dotted path dips to y≈150 and then *rises* to the stage's middle (240,135). That shows the stage moving up and sideways at the end, against the down arrow and a real near-vertical final descent.
Fix: make the path descend all the way and end above the stage's top, nearly vertical.

**case-rocketlab: FAIL (A).** (1) Both tanks feed one pump, so the drawing suggests fuel and oxygen are mixed before the engine. The card says "the fuel and oxygen pumps" (plural) and two motors per engine. Fix: draw two separate paths (fuel tank → pump, oxygen tank → pump), each pump driven by a motor (battery feeds both), with two separate lines into the engine. (2) The "bell-shaped nozzle" is a cone that narrows *downward* to the flame, which is only a converging chamber. A bell nozzle narrows to a throat and then widens toward the exit. Fix: chamber → throat → nozzle widening downward, flame from the wide exit. The alt then matches.

**case-spinlaunch: FAIL (A).** The rotation arrow runs clockwise on screen (the arc over the top from left to right, sweep-flag 1). At the rightmost point the object therefore moves *downward*, but the release arrow points *up*: it is released opposite to its velocity.
Fix: reverse the rotation arrow (counter-clockwise) or point the release arrow and payload downward from (300,160). The tangent itself is correctly perpendicular to the arm.

**case-isar: PASS.** The separation line is at the stage joint, the lower stage drops away relative to the upper one, there are six satellites (matches the card), and the caption says the vehicle is generic and not Spectrum's. Optional (C): a dotted arrow straight down hints that the spent stage falls at once; it actually keeps rising briefly.

**case-astroscale: PASS.** The bars measure 292 px and 88 px: ratio 0.301 against 15/50 = 0.300, so the scale claim holds. Distances and dates match the card. Object sizes are not to scale, but the caption claims scale only for the distances, so this is acceptable.

**case-kuva: PASS (physics).** The splitting into narrow bands and the different reflectance curves for two materials are correct and generic. Required, though not physics: the alt says the light fans out "inside the satellite", but the fan is drawn below the satellite body, from (180,80) to the strip. Fix the alt or move the fan.

**case-varda: FAIL (A).** The capsule is rotated 40°, so the heat-shield normal points down-left, about (−0.64, 0.77). At the capsule the path heads down-right, about (0.85, 0.5): the angle between them is ≈ 95°. The shield and the hot-air lines face sideways, not forward, contradicting the alt and caption ("heat shield faces forward / faces the hot air").
Fix: rotate the capsule about −58° (shield normal along the velocity) and put the wavy hot-air lines ahead of the shield. Optionally place the capsule on the dotted path.

No logos or company images. No diagram shows a company-specific fact the card does not state (Isar's and SpinLaunch's drawings are explicitly generic).



## Delta 2026-12-13

Overall: PASS. I checked the coordinates in the current SVGs. Note: `kaaviot-1280.png` still shows the round-1 versions of ICEYE, SpaceX and Rocket Lab, so it is out of date. Render it again before the visual reviewer looks.

- **case-iceye: PASS.** The satellites sit at x = 80, 225 and 370, symmetric about the patch at x = 225. The solid beam is close to vertical and ends at the patch. The caption now says the real beam points to the side of the ground track, out of the drawing. (C: the left faded beam starts at x = 90, not 80. This is not a finding.)
- **case-spacex: PASS.** The path ends at (240, 34), 10 px above the nose, and its last segment heads straight down (control point (240, 20)). The rise before it reads as the coast arc. The path no longer climbs into the stage.
- **case-spinlaunch: PASS.** The arc has sweep-flag 0, so it runs counter-clockwise on screen, and its arrowhead at (130, 78) points along that motion. At (300, 160) the velocity is therefore upward, the same direction as the release arrow, and perpendicular to the arm.
- **case-varda: PASS.** The capsule centre (137, 70) lies on the path at t ≈ 0.33, where the tangent points 25° below horizontal. With the 60° rotation, the shield normal points 30° below horizontal, about 5° from the velocity. The hot-air lines are ahead of the shield. The alt and caption match.
- **case-rocketlab: PASS.** Each tank has its own pump on its own line, and each pump is driven by its own motor; one battery feeds both motors. Two separate lines run into the chamber. The chamber narrows to a throat (y ≈ 205) and then widens to the exit (y = 272). The alt matches. (C: the nozzle widens as a straight cone, not a curved bell. That is fine for a schematic.)
- **case-kuva (alt): PASS.** The alt now says the light fans out "below the satellite", which matches the drawing.

No required fixes.
