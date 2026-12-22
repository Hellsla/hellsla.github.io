VERDICT: PASS
CONTENT-HASH: f691a47c1f2aae70

## Blocking

## Polish
- content/en/FY7/fy7-14/lesson.md:43 — aria-label of the phase figure opens "Formula picture", a literal rendering of "Kaavakuva"; the figure is a schematic of the two waves — "Schematic diagram".

## Checked
- Sim change (work queue 91): only drawing changed (gradients, glows, swatch shadow, ray halo) and the media labels now use `tx()`; the English canvas shows "air, n = 1.00", "soap film, n = 1.33" with a decimal point (fy7-14-sim-1280.png). `R()`, `state()`, wave amplitudes `r1`, `r2(1 − r1²)`, phase `2π·2nd/λ`, `kind` and the `simState` keys are untouched; before/after captures show the same curves, markers and readouts.
- Recomputed in one script with my own single-layer Fresnel formula; every English number agrees: 413.5 nm; soap maximum 103.38 nm, 7.71 %; 20 nm 0.74 %, 50/150 nm 3.81/4.60 %, 207 nm ≈ 0; bare glass 4.26 %; MgF₂ 99.6 nm, 1.26 %, 199 nm 4.26 %; √1.52 = 1.23; 5 µm film 14 constructive.
- Worked example 1010.8 nm → 673.9 and 404.3 nm, destructive 505 nm, k = 0 and 3 outside the visible range; symbolic form first.
- koe-3 at 200 nm: 532 nm cancelled, violet 5.83 %, red 3.77 %, magenta; matches the bands figure.
- Graph figure to scale (4.26 % line, coated 2.21/1.26/1.60 % at 400/550/700 nm on the 44.4 px per % axis).
- Phase-reversal rule and the swapped conditions for two (or zero) reversals stated with normal incidence; oil on water and water on glass classified correctly (check-1 has exactly one correct option).
- siirto 204.08 nm (mistakes 300, 102.0, 408.2 nm); tarkistus-2 443.3 nm (1330 nm IR, 266 nm UV); recall 975/650 = 1.5; virhe distractors and feedback correct.
- Experiments isolate d (koe-1, koe-2) and λ (koe-3); q and R are simState keys; koe-2 at d = 0 reads "bare glass" 4.26 % (capture).
- Model limits stated in the sim's assumptions box; readings called model values.
- Hash f691a47c1f2aae70 at the start and at the end.
