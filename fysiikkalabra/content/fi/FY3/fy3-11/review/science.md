VERDICT: PASS
CONTENT-HASH: 11e87a699afb83f3

## Blocking

## Polish
- lesson.md:146 — "Kiertoprosesseja ei tällä kurssilla lasketa" sits uneasily with the scope note (B 321: the cycle process and its pV graph are treated in fy3-11), and exp-2 has the student read the net work as a pV area. Not a physics error. Suggested fix: "hyötysuhteita ei johdeta".
- lesson.md:315 — "vain, jos kaasu jäähdytetään ennen kuin mäntä palautetaan" is stricter than the physics: the heat can also go out during the return, since what matters is a lower return pressure. Ydinajatus says it more carefully. This is C; optionally soften to match Ydinajatus.
- lesson.md:146, 309 — the simulation shows that Q₂ is unavoidable for this one cycle only. The text rests on "Kokemus osoittaa", so this is C; "tässä kierroksessa" would close the gap.

## Checked
- I recomputed every number in one script and found no discrepancy: pred-1 300 J; exp-1 400 J and ΔU 600 J (all three mistakes); exp-2 A: Q₂ 500 J, W 0; exp-2 B: 650/550/100 J, η 15 %; kertaus 250 J; virhe 360 J; suunnittele 800 MW (all four mistakes); siirto 22,5 MW; check-2 450 J; check-c2 2,0 kWh and ε 3; worked example 0,380/310/0,880/60; exit ticket 100 J and 18/42 kW; lesson-answers.py.
- sim.js implements the monatomic ideal-gas model of the spec and the boxes. The isochoric heats are (3/2)VΔp, the isobaric ones (5/2)pΔV, and W = (p₁ − p₂)ΔV equals the energy that lifts the weight between the shelves. Time is simulated, so speed changes only the pace; η is published only after a finished cycle.
- In exp-1 only Q varies; in exp-2 Q and p₂ are locked and only the return mode varies. The measured simState keys exist, and the value "sama paine" matches the sim.
- In every choice item exactly one option is correct, and every distractor's feedback gives the right physics and model values.
- The sign of ΔU = Q + W is consistent throughout (the Kaava section, the summary, kertaus, virhe, the calc box, prior).
- Electrical efficiency and total efficiency are kept apart, ε is not called an efficiency, and "lämmöksi" appears only in a wrong option.
- The figures' arrow widths are to scale (60 = 24 + 36; 60 = 20 + 40), and the pV and piston figures are correct.
- Carnot is stated only qualitatively, as a limit, and everything stays inside FY3 scope.
