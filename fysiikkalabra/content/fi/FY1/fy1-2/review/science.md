VERDICT: PASS
CONTENT-HASH: 500d8d9a6afc7245

## Blocking

## Polish
- lesson.md:160 and exit-ticket.json:8 — $350\,\text{m} = 0{,}35\,\text{km}$ drops a figure and $0{,}50\,\text{mm} = 500\,\mu\text{m}$ gains one under the lesson's own trailing-zero rule — write $0{,}350\,\text{km}$ and $5{,}0\cdot10^{2}\,\mu\text{m}$.
- inquiry.json:351 (siirto) — the shown quotient $4{,}842\cdot10^{8} : 1{,}496\cdot10^{8}$ gives 3,237, not the printed 3,236 (which comes from the unrounded distance) — show $4{,}8416\cdot10^{8}\,\text{km}$ in the intermediate step.
- inquiry.json:66 (ennuste-1, "Noin tunti") — $7\,\text{AU}$ is called "vähän vähemmän" than $9{,}5\,\text{AU}$; it is about a quarter less — "selvästi vähemmän".
- inquiry.json:115 (simulaatio, `howto`) — the wheel now scrolls the picture only after the canvas has focus, but the text promises the wheel without that — add "klikkaa ensin kuvaa".
- sim.js:444 and sim.js:462 — `lab()` calls `noStroke`, so every tick after the first label is missing: the ruler has none after the first Gm number (seen at Earth and Saturn), and the log bar has them only for 10⁶–10⁷ — set the stroke again inside both loops. Labels and positions are right.

## Checked
- One script recomputed the lesson and inquiry numbers: AU light time 499 s = 8,32 min; Neptune 4,50·10⁹ km and 4,17 h; Mercury 3,22 min; Saturn 79 min; siirto 3,236 AU/a; the common-mistake values.
- Voyager 2 model: all four table rows; 1.1.2026 142,2 AU and 19,7 h; 15.2.2026 142,6 AU, within the stated 1 AU of JPL's distance from Earth; slowing about 0,08 km/s, stated as about 0,1.
- Simulation run in Chromium: n = 7, 8, 9 give 33,4, 334 and 3336 s; dates give the expected vAU and vTh; no page errors.
- Light pulse run at all three paces: distance/time is 299 792,458 km/s each time, so pace changes only the animation.
- Wheel run: no movement without focus, scrolls after a click.
- Scale from the code: Sun 401 px, Moon 110 px from Earth, Neptune 1,29·10⁶ px; Saturn's ring radii realistic. Model limits (one line, constant speed, Sun-referenced time, enlarged probe) are stated.
- koe-1 varies only n, koe-2 only the date; `simState` gives the measured keys.
- Choice items read: one correct option each, distractors wrong for the reason given.
- Worked example: symbolic first, conversions, rounding from 30,1 AU, real check.
- Definitions, SI and scale tables, unit analysis with its limit; quantity figure to scale, conversion figure's numbers right and its "not to scale" stated only in its aria-label.
