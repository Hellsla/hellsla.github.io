VERDICT: PASS
CONTENT-HASH: f808d1be778b4b3d

## Blocking

## Polish
- [Minor] sim canvas, label "ilmakehä" — dark blue text sits on the gradient where the sky turns from navy to light blue, so its contrast is weakest at the left edge (more so at 360 px, where waves also cross it) — if the label colour is touched later, give it a light halo or place it on the light part of the sky. The label is unchanged by this diff, so it may wait.

## Checked
- Delta (sim.js drawing only). Opened extra-fy2-8-c-0-390, c-280-1280, c-420-390, c-560-1280 and extra-fy2-8-koko-360 (whole simulation at 360 px).
- Shaded atoms, glow on absorbing molecules, fading waves, stars, hills, shaded ground and glass thermometer: the picture is clearer and more professional. Colour meaning is as before: yellow is solar, red is heat radiation, orange glow is absorption.
- Labels Aurinko, avaruus, maanpinta, the thermometer scale (LaTeX) and the legend are all readable, with no clipping or overlap on the canvas. Stars avoid the words. The thermometer card and ground strip look right at both widths. The snow state (0) and the grass state (280–560) both show correctly.
- The controls and closed boxes under the canvas are intact at 360 px.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 5
