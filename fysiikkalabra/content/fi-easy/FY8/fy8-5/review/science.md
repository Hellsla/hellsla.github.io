VERDICT: PASS
CONTENT-HASH: 9200df097ff85e04

## Blocking

## Polish
- inquiry.json:117 (sim `model`) — the see-through note names only grey hits. In 2s, blue outer-shell hits also show up in the untinted gap — add "2s-tilassa myös sinisiä pisteitä näkyy raon kohdalla".
- inquiry.json:392 (tarkistus-3 Järkevyys) — 10,2 eV is the longest-wavelength UV (Lyman) line, not one of the "lyhyimmät viivat" — write "kuten vedyn spektrin ultraviolettiviivat".
- lesson.md:1191 — "hylkivät toisiaan. Siksi 2s alempana kuin 2p": this is a fair C simplification. Optionally add that 2s reaches nearer the nucleus and is shielded less.

## Checked
- One script recomputed: 3d→2p 1,8889 eV and 656,47 nm → 656 nm; 2p→1s 10,2 eV; siirto 2700 (the 5400 and 3000 mistakes are right); 18 electrons; the pysähdy answers. All agree with lesson-answers.py.
- My own integration: 1s r90 = 0,1408 nm; 2s and 2p 90 % extents 0,483 nm; 2s gap 0,096–0,118 nm; peaks at 0,053, 0,277 and 0,212 nm. These match the text, the spec and the model answers.
- Sim sampling is exact: Gamma(3, ½) for 1s, Gamma(5, 1) for 2p with μ = ∛(2u−1), and an inverse CDF for 2s. The threshold is a constant-density surface. The 2p projection equals its cross-section.
- Ported the sim's mulberry32: seeds 1–4 give 8, 9, 9, 10 (N = 10) and 918, 901, 908, 903 (N = 1000), as ennuste-1 quotes.
- The experiments isolate N (koe-1) and orb (koe-2). simState gives k, out, frac, rpeak and R.
- Cloud figure is to scale: 902 blue and 98 grey hits, radius 0,141 nm. The grey hits inside the circle are explained by the see-through view.
- Levels figure is to scale (23,5 px/eV), with 1 + 4 + 9 boxes and the arrow at 656 nm. The Ennuste-2 option figures match their texts.
- Exactly one correct option in each choice item, and every feedback's reason is right. Conditions on nodes and energy (hydrogen only) are stated.
- The exit ticket and the summary agree with the theory. Scope fits FY8.
