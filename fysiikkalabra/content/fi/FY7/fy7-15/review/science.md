VERDICT: PASS
CONTENT-HASH: e567af214f0f8c88

## Blocking

## Polish
- inquiry.json, `ennuste-kierto` (correct option), `johtopaatos` (criterion 3) and lesson.md, Malusin laki — NYT "aluksi hitaasti ja sitten nopeammin" -> UUSI "aluksi hitaasti, sitten nopeammin ja lopussa taas hitaammin": the graph and the `johtopaatos` model answer (12,5; 25; 12,5 percentage points) show the slowing near 90°. (Repeated.)
- inquiry.json, `tarkistus-3`, last criterion — NYT "Luen kokeen 1 taulukosta, että …" -> UUSI "Kerron kokeen 1 taulukon tai laskun perusteella, että …": the prompt does not ask for the table, and a calculated 12,5 % is also right. (Repeated.)

## Checked
- Full review; every number recomputed with own formulas from the task texts.
- Simulation change: the angle between the axes is now min(d, 180° − d). Run in the browser at 11 settings: 0° and 180° both read 0°, and 170° with 10° reads 20°; I1, I2, I3 and cos² agree with my own Malus chain at every setting.
- Simulation picture: hatching, wave plane and the views along the beam agree; the wave's amplitude follows √I; limits are stated.
- Experiments: `koe-1` varies θ3, `koe-kalvo` θ1, `koe-2` θ2, the rest locked or without effect; model values 50,0; 46,7; 37,5; 12,5; 0 % and 12,5 % at 45° with three films are right.
- Numeric: 37,5 %; 2,128 m; 2,066 mW and every mistake value (75; 43,3; 33,3; 1,203; 1,279; 3,214; 1,033; 2,934) are right.
- Line fit: gradient 360,7 lx, constant term 14,6 lx, uncertainty of the gradient 2,4 lx.
- Worked example 281,8 -> 282 W/m²; `virhe` 25 W/m²; Brewster 53,1°, 56,3° and refracted 36,9° (Snell agrees).
- Figures: components, three films, glare, Brewster (right angle, dots only in the reflected ray) and fit show the right physics.
- Choices: one correct option each, distractors wrong, feedback right; explain answers and exit ticket agree with the theory.
- Scope: Malus and Brewster are marked as extension; the core path is qualitative.
