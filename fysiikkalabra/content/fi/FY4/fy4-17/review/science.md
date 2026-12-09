VERDICT: FAIL
CONTENT-HASH: efc89c48409ea541

## Blocking
- lesson.md:199 and exit-ticket.json:4 — **A.** The ship's mean density is defined as "massa jaettuna koko syrjäyttämällä tilavuudella" (exit ticket: "syrjäytetyllä tilavuudella") and then said to be smaller than water's. For any floating body, m/V_syrj = ρ_neste exactly, because that is Archimedes' law with F_noste = G. So under the definition given, the claim is false. — Fix: define it as the mass divided by the hull's whole volume, air spaces included ("massa jaettuna rungon koko tilavuudella ilmatiloineen"), in both places.
- inquiry.json:37 (`kertaus`, the "Yläpintaan" feedback) — **A.** "alapinnan päällä on sitä enemmän: myös koko kuutio" gives the cube itself as part of what presses on its lower face. That is the wrong cause: the liquid pressure at the lower face depends only on its depth, p₀ + ρgh, and the cube's weight plays no part. It also undercuts the mechanism of the chapter's very next step. — Fix: "Alapinta on syvemmällä, joten sen kohdalla vesipatsas on korkeampi ja paine suurempi."
- lesson.md:193 and figure `ydin` (lesson.md:66, the *uppoaa* and *nousee* columns) — **B.** The text says "Jos kappale vapautetaan, liikeyhtälö on F_noste − G = ma". The figure draws a moving cube (with a v arrow) with only G and F_noste. That holds only at the moment of release, or when the liquid's resistance is neglected. The lesson's own simulation draws F_v while the cube moves, so the theory and the sim disagree about the forces on a moving body, and a student could think a sinking body keeps the acceleration (G − F_noste)/m. — Fix: add "heti vapautushetkellä, kun nesteen vastusta ei vielä ole" (or "kun nesteen vastus jätetään huomiotta") to line 193, and say the same in the figure's caption.

## Polish
- lesson.md:66 (`ydin`, *kelluu* column) — The floating block is 28/50 = 56 % submerged. The caption puts it beside wood at 600 kg/m³ (the *nousee* column), and the `kaava` figure shows 60 %. Consider drawing it 60 % submerged, so the two figures agree.
- inquiry.json (`siirto`) — The boat pressed "koko vene veden alla" is an idealised limit (it would ship water). The text states this as a condition, so it is acceptable; "kunnes vesi on reunojen tasalla" would be more realistic.

## Checked
- Round-1 items fixed: the sim now settles a floating cube exactly at y = ρ_k L/ρ_n (F_noste = G, 45,0 / 91,7 / 57,6 %). Ice weight is 9,00 N. The `ydin` arrows are to scale (aluminium 29,5/80 = 0,369 against 1000/2700; wood 80/48 = 1,667). The Tiivistelmä states the full-submersion condition.
- One script recomputed everything: G 4,41 / 9,00 / 26,5 / 76,5 N, 9,81 N, 133 N, 4,91 N, ρg = 9,81 kPa/m, 57,6 %, 89,9 %, worked example 6,40·10⁻⁴ m³ / 0,640 / 6,40 cm, siirto 288 kg (fbd 2943 N), check-2 0,320 dm³, check-3 2,65 / 0,981 / 1,67 N, person 0,886 N against 687 N. All agree with lesson-answers.py and the text.
- Figures `kaava` (60 %) and `esimerkki-tulos` (80/125 = 64 %) are to scale.
- Predictions 1–3 and Kokeet 1–4: exactly one correct option each, and the distractor feedback is right. Each experiment locks all but the varied parameter. simState gives G, Fn, Fp, Vs, FnS, VsS, fracS and NS at those initial states.
- check-1 options a–d: each wrong figure has exactly one error, as its `wrong=` says. `malli-lanka`: T + F_noste = G, with F_noste the shortest. The check-3 criteria match the task.
- sim.js: buoyancy from the submerged height only; N = G − F_noste on the bottom; the rod-force sign; drag against v. The model box states its limits (no added mass, no buoyancy in air).
- Scope is inside FY4 (B 321). Ceiling N points down under the helium balloon. Air density is 1,29 kg/m³.
