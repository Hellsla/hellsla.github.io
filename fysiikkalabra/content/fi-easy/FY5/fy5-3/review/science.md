VERDICT: PASS
CONTENT-HASH: 90f6ae99f2cd2e3f

## Blocking

## Polish
- lesson.md:175 (two-radii aria-label) — "kaksi kohtaa A ja B ovat samalla säteellä" can be read as "the same radius", which contradicts r and 2r in the next sentence — write "samalla säteen suuntaisella viivalla" or "samalla puolalla".
- lesson.md:161 — the formula name "kierrostaajuus" differs from the term "pyörimistaajuus" used everywhere else in the text and in the glossary. If the MAFY name has to stay, say once that the two words mean the same thing.
- inquiry.json siirto solution "Järkevyys" — "noin sata kertaa nopeammin kuin matkustajalentokone": 108 000 km/h / 900 km/h ≈ 120. Either "yli sata kertaa" or leave it as it is (order of magnitude).
- assets/sims/fy5/fy5-3/sim.js:797–839 — the interface strings (Käynnistä, Katkaise naru, Näytä aiemmat nopeudet, Naru on ehjä., Naru katkesi) are literals, not under `lang/fi.json` `sims.<name>` (house rule; this is not physics).
- sim.js:824 — before the start (t = 0) the readout shows |Δv̄| = 1,63 m/s from a virtual earlier twelfth of a lap. This is harmless, but it could show "–" until the puck moves.

## Checked
- One script recomputed all the numbers (Kaava 2,0 and 0,75 1/s; Esimerkki 28,90 → 29 m/s, 0,050 s, 104 km/h; 1,57/3,14 m/s, ratio 2,0; kertaus 9,4/4,7/3,0 m; virhe 13/6,6/26 m/s; siirto 29,886 km/s and its mistake values 4,76, 107 589 and 29 886; tarkistus-2 71,99 m/s, 144, 4320, 260 km/h; exit 0,25 1/s, 4,0 s, 3,0). Every value agrees with lesson-answers.py.
- Physics: the velocity is tangential, the speed is constant and the velocity changes. After the release, the first law gives tangential motion with the same speed. The net force points to the inside, and a_n is left to the next chapter. No angular quantities, so the content stays inside the FY5 scope note.
- Esimerkki: symbolic v = πdf before substitution, conversions, 2 significant figures justified by 46 cm, and a real check by two routes.
- Ennuste 1: exactly one correct option. Each distractor's feedback names the missing outward force or memory. Option figures 2–5 checked: tangent ⟂ string at about 45°, the "between" option at 45°, radial, and curve, all matching their captions and the counterclockwise arrow.
- Ennuste 2, kertaus, virhe and tarkistus-1: exactly one correct option each, and every distractor's feedback is correct.
- sim.js: exact position from t, v = 2πr/T, release keeps (vx, vy), and α and v_irti are measured from the real displacement (90°, unchanged speed). Δv̄ is 0 after the release. The ice boards distance is √(3,8² − r²)/v. The panel's own scale is stated in `model`.
- Experiments: koe-1 and koe-2 lock T and vary r, and koe-3 locks r and varies T. The initial values are on the slider grids (r 0,5–3, step 0,5; T 2–10, step 1). simState gives alpha, v, vIrti, s, t and f.
- Figures: in two-radii, the arc and arrow ratio is 2 as the figure claims (to scale). In hero, the arrows are tangential and match one sense of rotation. tangent, release and dv agree with the text.
- The johtopäätös model answer and its criteria, tarkistus-3 (hammer throw), the exit ticket and the summary say what the theory says.
