VERDICT: PASS
CONTENT-HASH: a7d56918987911bc

## Blocking

## Polish
- lesson.md:157 — television is listed under radio waves "yli 1 m", but Finnish terrestrial TV (UHF, about 470–694 MHz) has λ ≈ 0,43–0,64 m, which falls in the table's own microwave row — drop "televisio" or name only FM radio.
- lesson.md:266 — the T⁴ sentence says "Kappaleen"; the exact law is for a black body (the sentence before it says so) — "Mustan kappaleen pinta-alaa kohti …".
- lesson.md:166 — radio waves, microwaves and infrared raise the internal energy only when absorbed — add "aineeseen imeytyessään".
- inquiry.json, ennuste-huippu option figures — the 6000 K peak is drawn about 1,6 times the 3000 K peak; the model's ratio is 32. The axis has no scale, so nothing is wrong, but the aria-label could say the heights are not to scale.

## Checked
- All lesson and inquiry numbers recomputed with own formulas; every one agrees with lesson-answers.py (3,0 m; 12 cm; 9,66, 9,44 and 3,62 µm; 502 nm; 5773 K).
- Numeric tasks: siirto 1072 nm (mistake 1193), tarkistus-2 1380 K = 1107 °C (mistake 1653); virhe 2,47 and 3,22 µm, bT = 2,61 m·K². Rounding and tolerances sound.
- Planck peaks by an independent grid search: 966, 644, 483, 9659 nm; λ_max T constant.
- Visible share by own integral: 7,0 % at 2700 K, 43,9 % at 5800 K, under 0,01 % at 300–900 K.
- Simulation run in the browser at ten temperatures in both ranges: simState agrees with my values; glow starts at 800 K as the text says; units and scale prefixes right.
- koe-1 and koe-2: the wavelength range is locked, only T varies, all asked temperatures are reachable with the slider.
- Every choice task has exactly one correct option; distractor feedback is right.
- Figure wave: E × B points along c, fields in phase; spectrum limits match the table; curves' peaks 100, 40 and 13 MW/(m²·µm) correct.
- Conditions stated: plane wave far from the source, black body, kelvins, wavelength spectrum rather than frequency, classical model.
- Scope: no photon or quantum explanation; Stefan–Boltzmann only qualitative and as a ratio.
