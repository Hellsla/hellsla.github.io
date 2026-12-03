VERDICT: PASS
CONTENT-HASH: ad36d53a5db494a3

## Blocking

## Polish
- lesson.md:187 (pair figure aria-label) — "57 W muuttuu lämmöksi", "7 W muuttuu lämmöksi" while the text and labels say lämpöenergia/lämpö; FY2 may keep it, but "muuttuu lämpöenergiaksi" matches the rest of the chapter (C).
- inquiry.json check-patteri, third option feedback — "patterin ja johtojen lämpeneminen on hyötyä": true for the parts inside the room; "huoneessa olevien johtojen" makes the system boundary explicit (C).

## Checked
- Hash ad36d53a5db494a3 at the start and the end.
- Recomputed in one script with my own formulas all 29 lesson-answers.py values (figures 5/95 J, 60/57 W, 10/7 W; example 360/324/36 kJ; retrieval 1800 J; koe-1 600/150/450 kJ, 75 %; ennuste-2 2/38 W; koe-2 400/20, 800/40 J; transfer 250 W and mistakes 1250, 15 000 W; motor 80 % and mistakes 20, 125 %; Sankey 80 %) plus distractor numbers (24 kW, 24/16 W, (2,4+5,6):8,0 = 100 %) and the exit ticket (70 %, 150 J; 50 W, 150 W): all agree.
- η = E_a/E_o = P_a/P_o with the steady-power condition stated where the time cancels; E_o = E_a + E_h; the guardrail limit sentence used verbatim; resistance heater ≈ 100 %; scope stays at one device's efficiency, no chains, no internal energy, FY2 "lämpöenergia".
- Table values (5, 30, 90, 90, 25, 20 %) are labelled typical rounded values; the petrol engine's load dependence and the visible-radiation simplification (luminous flux) are stated.
- Worked example: seven stages, symbolic first, 2 s.f. justified, check by 10 % and by sum.
- Every prediction and check has exactly one correct option; every distractor's feedback is right (ennuste-1, ennuste-2, koe-2, virhe, tarkistus-1, check-patteri).
- koe-1 and koe-2: device and P_o locked, only t varied; screenshots show the sim at 60 kW/25 % and 40 W/5 % after Aseta alkutila; simState gives Eo, Ea, Eh.
- sim.js implements P_a = ηP_o, E = Pt, arrow widths 100, η·100, (1−η)·100 px; the Mallin oletukset box states constant η, steady power and that the sim does not measure η.
- Figures 2 and 3 (shots) are to scale: 5/95 split, LED input one sixth of the filament lamp's, equal green arrows.
