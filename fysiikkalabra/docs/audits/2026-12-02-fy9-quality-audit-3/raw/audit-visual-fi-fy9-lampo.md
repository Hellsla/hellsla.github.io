VERDICT: PASS
CONTENT-HASH: 72129cac0a084efb

## Blocking
(none)

## Polish
- [Minor] inquiry.json exit ticket (Pohdintatehtävä 1, capture tarkista-390-1) — the answer chain ends `= 150 J:` with a stray colon set inside the maths, before the sentence continues — reads as a typo in the display row — move the colon out of the formula (or drop it).
- [Minor] sovella solutions, "Jäätä juomiin" Sijoitus (sovella-390-6, 1280-5) — units written as stacked `\frac{J}{kg·K}` and `\frac{J}{kg}` and none on the terms `37 800 + 334 000 + 25 140`, while the prose and the rest of the unit use `J/(kg·K)`; the cramped stacked fraction is hard to read at 390 px — write `\text{J/(kg}\cdot\text{K)}` and give the summands their units, same for `804 480 J : 25 140 J/kg`.
- [Minor] same unit, Pohdintatehtävä 2 (`12·10^{-6} 1/K · 10 m · 35 K ≈ 4 mm`, tarkista-390-1) — the chain opens with a bare numeric expression, not the quantity it computes (house rule "every chain shows what it computes") — start with `\Delta L =`.
- [Minor] notation across the unit — unit.md uses `l`, `l_0`, `\Delta l`, while lt-6 and the Radiomasto solution use `L`, `L_0`, `\Delta L` — pick one symbol for length expansion (for science: check against MAFY symbols).
- [Minor] kartta figure at 390 px (selita-390-1/2) — the small serif sub-labels (`→ lämpeneminen`, `Q_luovutettu = Q_vastaanotettu` in the green pill) render at about 12 px and are tight in their pills — acceptable, but slightly larger sub-label text or a shorter pill text would help.

## Checked
- Opened: intro-1280 (hero, Tällä tunnilla opit, Pohjatiedot), selita-390-1/2/3 and selita-1280-2 (Ydinajatus, kartta, all formulas, kayra graph, pysähdy boxes), ennusta-390-1, tutki-390-1 (aineisto graph), sovella-390-1/3/5/6/9, sovella-1280-5/7, exercises-1280, tarkista-390-1/5, contact-2 and contact-3 (teacher pages, remaining tasks overview).
- Hero, kartta and kayra judged from captures: restrained flat style, subject in the middle third, graph has units, axes, labelled phases, point at -10 °C marked, bracket labels distinct from the curve.
- The s3 graph (solutions.md:107–189) is inside closed exercise solutions and has no capture; I could not render it (no browser in this session). I read its SVG source: axes 2,5 px, ticks every 100 W / 10 g, labels at 400/800/1200 and 50/100/150, five measured points with white ring distinct from the dashed extension, circled reading points, orange intersection, all labels LaTeX, aria-label complete. Not verified visually.
- Decimal comma checked on the built page: tables and prose show `0{,}60`, `2,03`, no decimal points found in captures.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
