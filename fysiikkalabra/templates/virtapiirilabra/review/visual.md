VERDICT: FAIL
CONTENT-HASH: d84c17c57e82

## Blocking
- [Major] Circuit diagram, voltmeter (preset "Pariston kuormituskäyrä", 390 and 1280; lab.js drawMeter, `mark`) — the reading box covers the voltmeter's plus sign; only a stub shows. The how-to relies on this polarity. — Add the plus sign's rectangle to `boxes` under its own key (e.g. `${key}|plus`), so the label placement avoids it for this and the ammeter's sign; also count the dashed selection frame so it does not cross the sign (preset "Virran ja jännitteen mittaus", voltmeter selected).
- [Major] Circuit diagram, voltmeter leads (all presets with a voltmeter; lab.js drawMeter, the `g.mid` circle) — the drag handles are drawn as hollow circles in each lead. In a circuit diagram that symbol means a terminal or a break, so the meter looks disconnected, and students may copy it. — In diagram view draw the lead as a plain line to the filled junction dot; show the handle ring only while the voltmeter or that probe is selected or hovered (the hit area can stay).

## Polish
- [Minor] Mallin oletukset (fi, en, fi-easy), lamp formula — $R$ is never named. — Add "$R$ on lampun resistanssi nimellisjännitteellä" (en "$R$ is the resistance at the rated voltage").
- [Minor] Measurements box `meas_hint` — "Kytke piiriin mittari." still shows when meters are connected and Save is enabled. — Show that sentence only when there is no meter.
- [Minor] Unknown battery at 390 — the label "E = ?, R_s = ?" lies on the voltmeter's red lead (both views), and in the picture the red probe covers the plus terminal. — Include the leads in the label cost, or place this preset's voltmeter so the leads pass clear.
- [Minor] Real lamp label "6,0 V / 0,50 A" reads like the lamp's present readings. — Put it on one line as a rating, "6,0 V; 0,50 A" (for science/teacher: whether to mark it as nimellisarvo).

## Checked
- fi-1280, fi-390, fi-390-preset2, fi-1280-preset5 and preset6, fi-390 and fi-1280 diagram-open (how-to and model open).
- Own captures at 390 and 1280: unknown battery, rheostat with fitted graph (picture and diagram), real lamp, parallel and divider (diagram), meter selections, ideal short circuit, en unknown battery.
- 3x zoom of the diagram voltmeter; fi, en and fi-easy texts read in the packet; lab.css and lab.js drawing code.

## Scores
illustrations 3 · typography 5 · Finnish 4 · accessibility 4
