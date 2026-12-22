VERDICT: FAIL
CONTENT-HASH: 4f5b5a72a6969d95

## Blocking
- [Critical] assets/sims/fy7/fy7-8/sim.js (drawTrafo, coil/wire), muuntaja view at 390 and 1280: the circuit wires (y = cy ± 66) end on the iron core and are not joined to the windings. Secondary turns sit at cy ± 33 by default and at cy alone for N2 = 50; the primary misses too. The source and load appear connected through the core, or the circuit open: a physically misleading picture, inviting the misconception that current passes through the iron. Fix: run lead wires from each circuit end to the first and last turn (or spread the turns so both end turns meet the wires, for every N, including one turn), and draw the turns as one connected winding.
- [Major] sim.js readout, muuntaja view: N1 = 1000, N2 = 50, R = 200 Ω shows "I1 = 0,00 A" beside I2 = 0,06 A and P = 0,7 W. A zero primary current with power delivered misleads. Fix: keep two significant figures for small values (0,0029 A) or use mA.

## Polish
- [Minor] Readout "P = 16531 W": five significant figures; show 16,5 kW.
- [Minor] At 1280 the "Näkymä" select sits below the sliders it changes; place it first.
- [Minor] inquiry.json model: "Muuntaja on ideaalinen …" comes after the closing sentence about readings and omits the fixed U1 = 230 V and resistive load. Suggest, before "Lukemat ovat …": "Muuntajanäkymässä muuntaja on ideaalinen, U1 = 230 V (in LaTeX) ja kuorma on vastus. Sydämen magneettivuo on piirretty havainnollistukseksi."
- [Minor] inquiry.json howto: "Näkymä valitsee muuntajan tai siirtolinjan" comes last, after line-view instructions; move it first: "Näkymä-valinnalla valitset siirtolinjan tai muuntajan." The sim intro text describes only the line.
- [Minor] for science: the flux arrows show one fixed direction although the source is AC; consider double-headed arrows.

## Checked
- sim-390, sim-1280, lab-1280, exp-koe-1-390-1: line view, layout intact with the new select.
- Muuntaja view is not in the packet's captures; I captured it from preview/fy7-8.html into my scratchpad at 390 (default, N 200/500, N 1000/50) and 1280 (default, N 200/500); no page errors.
- Diff: howto and model wording.

## Scores
illustrations 2 · typography 4 · Finnish 4 · accessibility 4
