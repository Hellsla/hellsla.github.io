VERDICT: PASS
CONTENT-HASH: f808d1be778b4b3d

## Blocking

## Polish
- lesson.md:99 — "imevät tämän lämpösäteilyn" reads as all of it, while koe-1's distractor feedback and the sim's model box say "suurimman osan" — write "imevät suurimman osan tästä lämpösäteilystä".
- lesson.md:101 — "Ilman sitä merien vesi olisi jäässä" rests on the −18 °C value the paragraph itself calls not exact — soften ("todennäköisesti", or "paljon kylmempi").
- inquiry.json `simulaatio`.model / sim.js LEV[420] — settled +16 °C at 420 ppm comes from CO2 alone (14 + 3·log2(420/280) ≈ 15,75), and other forcings are left out. That is acceptable for FY2 (C); "vain hiilidioksidin vaikutus" would make it exact.
- sim.js:942–946, 968–969 — the control labels, the note and the readout are Finnish literals, not in `lang/fi.json` (house rule, not physics).

## Checked
- All 22 lesson-answers.py numbers recomputed independently: all agree (2,352 → 2,4 t; 820 kg; 43 kg; 49 000 t; 1200 t; 68; 41; 7,2 l → 230,4 MJ → 15,9 → 16 kg inside 15,68–16,32; the mistake values 13,2, 0,049, 4,9·10¹⁰, 15 900 are right).
- IPCC AR5 WGIII Annex III medians right, and biogenic CO2 = 0 is stated as a convention everywhere. WMO 2024 424 ppm right.
- Bar chart to scale (0,44 px per g/kWh, every bar fits its value).
- Scope: greenhouse effect is qualitative, −18 °C comes with its caveat, and there is no FY3 formula.
- Gasoline task: 32 MJ/l and 69 g/MJ are realistic; the solution is symbolic first and its rounding is justified.
- Every choice item has exactly one correct option, and every distractor's feedback is right.
- koe-1 varies only co2 (0/280/420/560). simState gives co2 and Teq (−18/+14/+16/+17) at those values; reset gives 420 ppm and 15 °C.
- sim.js: sunlight is never absorbed, and the absorbed share grows with the level. Emission goes as (T/255 K)⁴, and τ = 3 s gives a half-life of 2,08 s, matching the calc box. The redraw leaves step() unchanged, and the capture agrees with the model box.
- The explain model answers and the exit ticket agree with the theory.
