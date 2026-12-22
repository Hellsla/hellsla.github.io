VERDICT: PASS
CONTENT-HASH: ffca24b2ba7096c1

## Blocking
(none)

## Polish
- [Minor] sim, focus ring on the compass at r = 10 cm, 390 px: the 40 px ring covers the right edge of the magnet's N pole while focused. Fix only if wanted: a smaller outline offset for this handle.
- [Minor] sim, note under the canvas: "Vedä kompassia hiirellä tai sormella." omits the arrow keys that Käyttöohje mentions. Fix: "Vedä kompassia hiirellä tai sormella tai siirrä sitä nuolinäppäimillä."
- [Minor] inquiry.json howto: does not say which arrow does what. Add: "Ylös- ja alas-nuoli muuttavat etäisyyttä, vasen ja oikea nuoli suuntaa."
- [Minor] shared templates/sim-embed.js (not this lesson): the handle's aria-valuetext is bare numbers ("14, 90"), without quantity names or units.

## Checked
- Captures: sim-390, sim-1280, lab-1280, exp-exp-1-390-1; sim picture and layout intact.
- From existing preview/fy7-1.html (no rebuild), own screenshots: handle focused and after arrow keys at 390 and 1280; opened Käyttöohje at 390.
- Handle: 40 px at 390, 48 px at 1280; dark green focus ring clearly visible and follows the compass; arrows changed r 10→14 cm and φ 0→90°; accessible name comes from both slider labels.
- Changed wording reads correctly, including the case fix "vaakakomponentin". Touch drag not tried on a device.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
