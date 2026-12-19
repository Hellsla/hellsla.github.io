VERDICT: PASS
CONTENT-HASH: a4cfd247e1bb416c

## Blocking

## Polish
- lesson.md "Tiivistelmä", 2nd bullet — the extra energy is said to go to "käämien sisäenergiaksi", while the interpret solution says "käämien ja elektroniikan" — add "ja elektroniikan" so the two agree.

## Checked
- sim.js diff against origin/main: only drawing changed (gradients, a shadow, glow on the through-lines and the graph curve, a halo on the point); the physics, STEP, state(), simState, sliders and adapter are unchanged. Before/after captures show identical lines, curve and point. The fi-easy sim capture reads 0.501 µWb and 4.404 V at z = 3 mm, R1 = 20 mm.
- Sim numbers recomputed with my own Neumann double integral: 4.404/1.957/0.869/0.445 V at 3/10/20/30 mm, share 19.74 %, half at about 9 mm, R1 sweep at 20 mm 0.285/0.869/1.211/1.247/1.229 V (best 35 mm). At 3 mm the best R1 is 20 mm, so "Lähellä tämä pitää paikkansa" holds. Six lines at 3 mm and one at 20 mm.
- koe-1/koe-2: the initial, locked and varied values isolate the varied parameter; the measured keys exist in simState.
- Numeric answers and mistakes: 19.74 % (80.26, 506.6), 47.34 % (6.75, 147.3, 32.13), siirto 0.775 mT (9.30, 4.87, 7.75·10⁻⁵ mT; about 15 × the Earth's field), check 25.1 % (40, 74.9), exit ticket 20 dB, virhe 1 %.
- Fibre: 4.9 µs/km, half at 16.7 km, under 2 % after 100 km (1.58 %), pysähdy 9.0 dB → 13 %, worked example 16 dB → 0.050 mW, and its 2.5 % check is real.
- Graph: the polyline points are the same as in fi and correct to scale (25 km: 35.5 %, 15.8 %; half-power marker at 16.7 km); the alt text agrees.
- The simplified text keeps every condition: A = aL "kun kuitu on koko matkalta samanlaista", "Induktiolämmitys ei kuitenkaan aina vaadi ferromagneettista ainetta", and the ferrite, skin-layer and Lenz explanations. The added definitions ("pyörrevirta on sähkövirta, joka kiertää metallikappaleen sisällä", "absorboituu eli jää lasiin", "huippuarvo on jännitteen suurin arvo") are correct at this level (C).
- Hob figure (instantaneous opposite eddy current, C) and charger figure agree with the text and the sim.
- Predictions, the review item, virhe and check-1: exactly one correct option each, every distractor's feedback is right, and the reveal gates are correct.
- Scope within FY7; physics identical to the Finnish version.
