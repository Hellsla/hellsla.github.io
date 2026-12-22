VERDICT: PASS
CONTENT-HASH: 389aec08b4bd7fba

## Blocking

None.

## Polish

- Järkevyys (all three languages): "Punasiirtymä on alle 0,1, joten v = cz pätee". The chapter says "likimain"; "pätee likimain" / "holds approximately" would match it. The condition itself is stated, so this is not an error.

## Checked

- 4 hand tests recomputed with my own code (Decimal, half-up): all match.
- All 300 rows recomputed from c = 299 800 km/s and the slope 18 000/250: every answer, sn and error value matches. Both error values are at least ten times the answer.
- c stored as 299.8 Mm/s gives the same number as the text's 2,998·10⁵ km/s; the error formulas' factor 1000 is right.
- Error models: cz left undivided; c used as the recession speed (c/H0 = 4160 Mpc). Each feedback describes what produces the value.
- Picture, measured in pixels: nine points; the line runs through the origin with slope 72 (17 325 km/s at 240 Mpc, expected 17 280) and through the grid point (250 Mpc, 18 000 km/s). A least-squares line through the origin fitted to the points gives 72.6, so "fitted" is fair. No slope or answer is marked. The alt text agrees.
- Range: z 0.0100–0.0500, d 41.6–208 Mpc, always inside the graph and below z = 0.1.
- Hubble–Lemaître law, symbols and unit of H0 agree with chapter fy8-16. fi, en and fi-easy have the same physics.
- `rutiini.py check` ok for this template; `physics_phrases.py`: 0 sentences.
