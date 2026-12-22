VERDICT: PASS
CONTENT-HASH: 9758ee06b9a1a5ef
## Blocking

## Polish
- inquiry.json `simulaatio.model` — the new backdrop (stars with glints and drifting specks among the galaxies at $10^{21}$ m, soft dust blobs among atoms at $10^{-10}$ m) is decoration, but at those scales it can read as real stars between galaxies or particles between atoms. "Piirrokset ovat havainnollistuksia" covers it loosely — add "taustan tähdet ja pöly ovat koristetta, eivät kohteita" if text is touched again.

## Checked
- sim.js diff since 6c9e2d05b1 (work queue 91): only drawing changed (backdrop(), glint(), floor shadows, a clip at the ground line, map highlight, whale, Everest, Sun limb, galaxy star dots). OBJ sizes, VIEW = 560, fadeIn/fadeOut, layout, mainObj, goTo, simState keys and the adapter are unchanged. DEEP is seeded after the existing arrays, so the earlier pictures stay the same.
- the new graphics do not change any scale: at $W = 10^{1}\,\text{m}$ the person and the whale are drawn as d/W·560 px (captures), and the Sun's darker limb is physically right.
- recomputed (one script, my own formulas, matches lesson-answers.py): exp-1 Δn = 5, ratio $6{,}47\cdot10^{4}$; exp-2 round(log 4,5·10¹²) = 13, round(log 9,5·10²⁰) = 21, Δn = 8; exp-3 midpoint −4, and mainObj at L ≈ −3,5…−4 gives the hair (n = −4); siirto d = 12 732 km, C = 40 000 km, r = 6366 km, 111 km/°; check-2 $5{,}79\cdot10^{4}$ and its inverse; the example $6{,}5\cdot10^{4}$; 1 mm = $10^{-3}$ m.
- magnitudes: 4 ly = $3{,}8\cdot10^{16}$ m; Sgr A* $2R_s$ at $4{,}3\cdot10^{6}\,M_\odot$ = $2{,}5\cdot10^{10}$ m; 93 Gly = $8{,}8\cdot10^{26}$ m; Milky Way $10^{5}$ ly ≈ $9{,}5\cdot10^{20}$ m; Sun/Earth ≈ 109; calc box 62 px is right.
- the figures' axis positions are to scale (scale-axis 5 decades/118 px, object-types 4 decades/104 px), and the "ei mittakaavassa" labels are where they belong.
- the predictions and exp-2 each have exactly one correct option, and every distractor's feedback is right. Tunnista: the neutron star is right, and the black-hole feedback (≳3 $M_\odot$) holds. The interactions choice: only 1 G, 2 EM, 3 strong (residual), 4 weak is right.
- theory: structure of matter, the heliosphere vs the Oort cloud, observable vs whole universe (expansion explains 93 Gly > 2·13,8), dominance by scale. All correct and inside the FY1 scope notes.
- the exit ticket (strong residual, range ~$10^{-15}$ m) and the check-3 model answer (31 decades) agree with the theory.
- hash 9758ee06b9a1a5ef at the start and the end.
