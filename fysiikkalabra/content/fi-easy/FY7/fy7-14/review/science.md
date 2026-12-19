VERDICT: PASS
CONTENT-HASH: 8c2927e6197ecf05

## Blocking

## Polish
- content/fi-easy/FY7/fy7-14/lesson.md:372 (also lesson.md:14, 258; inquiry.json:3, 91, 106, 384) — "valo heijastuu aineeseen, jolla on suurempi taitekerroin" reads as if the light went into the denser medium; the bold rule at "Puolen aallonpituuden siirtymä" says it right — "heijastuu rajapinnasta, jonka takana on aine, jolla on suurempi taitekerroin" or "heijastuu aineesta, jolla …".
- content/fi-easy/FY7/fy7-14/lesson.md:12 — "joka on yhtä ohut kuin valon aallonpituus" is looser than the glossary's "samaa suuruusluokkaa"; the 100–1000 nm range given right after keeps it from misleading — "joka on suunnilleen yhtä paksu kuin valon aallonpituus".

## Checked
- Sim change (work queue 91): only drawing changed (gradients, glows, swatch shadow, ray halo) and the media labels use `tx()`, which gives "n = 1,00" with a comma on this page (fy7-14-sim-1280.png). The model functions, wave amplitudes `r1`, `r2(1 − r1²)`, phase `2π·2nd/λ`, `kind` and the `simState` keys are untouched; before/after captures match.
- Recomputed in one script (own Fresnel single-layer formula); all fi-easy numbers agree: 413,5 nm; 103,38 nm, 7,71 %; 20 nm 0,74 %, 50/150 nm 3,81/4,60 %, 207 nm ≈ 0; bare glass 4,26 %; MgF₂ 99,6 nm, 1,26 %, 199 nm 4,26 %; √1,52 = 1,23; 5 µm film 14 constructive.
- Worked example 1010,8 nm → 673,9 and 404,3 nm, destructive 505 nm; symbolic first; sig figs justified.
- koe-3 at 200 nm: 532 nm cancelled, violet 5,83 %, red 3,77 %, purple; agrees with the bands figure.
- Graph figure to scale (4,26 % line; coated 2,21/1,26/1,60 % at 400/550/700 nm).
- The split Kaava section still gives both cases with their conditions (one reversal for soap film in air; two, or none, swap the conditions); pysähdy 665 nm right.
- Oil on water one reversal, water on glass two (check-1 exactly one correct, distractor feedback right); siirto 204,08 nm and its mistakes; tarkistus-2 443,3 nm; virhe options right.
- Experiments isolate d (koe-1, koe-2) and λ (koe-3); q and R are simState keys; model limits stated in the sim box; readings called model values.
- Hash 8c2927e6197ecf05 at the start and at the end.
