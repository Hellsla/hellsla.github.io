VERDICT: PASS
CONTENT-HASH: 575b9c99184d6d8f

## Blocking

## Polish

## Checked
- Sim change (work queue 91): the diff touches only drawing (gradients, glows, shadow, ray halo) and the media labels, now `tx(1, 2)` and `tx(1.52, 2)` with the page decimal sign; `R()`, `state()`, `amps()`, the wave amplitudes `r1` and `r2(1 − r1²)`, the phase `2π·2nd/λ`, `kind` and `simState` keys are unchanged. Captures before and after (alku, pinnoite d100, pinnoite d900 l650, saippua d500 l450, 390 and 1280 px) show the same curves, marker positions, ½λ marks (top always, bottom only on glass) and readouts.
- Recomputed in one script (own Fresnel single-layer formula), all agreeing with text, inquiry and lesson-answers.py: λ/n = 413,5 nm; soap max 103,38 nm, R = 7,71 %; d = 20 nm 0,74 %, 50 nm 3,81 %, 150 nm 4,60 %, 207 nm ≈ 0 %; bare glass 4,26 %; MgF₂ 99,6 nm, 1,26 % (= ((1,52 − 1,38²)/(1,52 + 1,38²))²), 50/150 nm 2,77/2,81 %, 199 nm 4,26 %; √1,52 = 1,23; 5 µm film 14 constructive (15 destructive: "lähes yhtä monta" holds).
- Worked example: 2nd = 1010,8 nm, k = 1: 673,9 nm, k = 2: 404,3 nm, k = 0 and 3 outside the visible range, destructive 505 nm; symbolic first, sig figs justified.
- koe-3: d = 200 nm, 532 nm cancels (R = 0), 400 nm 5,83 %, 700 nm 3,77 %: purple, as in the bands figure (purple strip at 200 nm).
- Graph figure is to scale: the 4,26 % line at y = 97 and the coated curve at 400/550/700 nm (2,21/1,26/1,60 %) at y = 188/230/215 match 44,4 px per %.
- Phase-reversal rule, one versus two reversals and the swapped conditions stated with their conditions (normal incidence, n on each side); oil on water one reversal; water on glass two (check-1, exactly one correct).
- siirto 204,08 nm and its mistakes 300, 102,0, 408,2 nm; tarkistus-2 443,3 nm (1330 IR, 266 UV); kertaus 975/650 = 1,5; virhe distractors and feedback right.
- Experiments: initial values, locks and varied parameter isolate d (koe-1, koe-2) and λ (koe-3); measured keys q and R are in simState; koe-1 answer 103,38 nm with mistakes 206,8 and 137,5 nm.
- Model limits said in the sim box (normal incidence, no dispersion or absorption, glass back face left out, slanted rays only for drawing, brightness scaled, model values).
- Hash 575b9c99184d6d8f at the start and at the end.
