VERDICT: FAIL
CONTENT-HASH: a7e10e1df4a1578c

## Blocking
- [Major] assets/pics/fy7/fy7-rutiini-sauva.png (both variants, all languages, 360 and 1280) — the picture is the chapter figure fy7-5/rod with every label removed: an empty meter circle, two identical red arrows on the electron, an unnamed brown arrow and blue arrow, unmarked crosses and dimension line — the student cannot tell forces, field and velocity apart, and the card's text never explains them; the chapter shows the same drawing labelled. Fix: bake the chapter's labels into the PNG (V, v, B, E, F_s, F_m, l as vectors/symbols as in fy7-5; an .en.png if the force subscripts differ), and name the charge, the forces, E and +/− in the alt texts. A changed picture needs the teacher's approval (current one approved, B 654).
  NYT (kuva_alt, fi): "Kiskojen väliin on kytketty mittari, ja oikealla oleva jana merkitsee kiskojen väliä." -> UUSI: "Kiskojen väliin on kytketty jännitemittari, ja oikealla oleva jana l merkitsee kiskojen väliä. Sauvan elektroniin magneettinen voima osoittaa alaspäin ja sähköinen voima ylöspäin. Sähkökenttä osoittaa sauvassa ylhäältä alas; yläpää on positiivinen ja alapää negatiivinen." (same content in en, fi-easy)

## Polish
- [Minor] content/{fi,en}/…/fy7-r-sauva.json, jannite step 7 — awkward, and "pieni" is no check. NYT: "Jännite on pieni, mutta se kasvaa suoraan verrannollisesti nopeuteen." -> UUSI: "Jännite on alle $10\,\text{V}$, mikä on tällaiselle sauvalle järkevää. Se on suoraan verrannollinen nopeuteen." (en: "The voltage is below $10\,\text{V}$, which is reasonable for such a rod. It is directly proportional to the speed.")
- [Minor] content/fi-easy/…, kuva_alt (both) — "oikea" reads as "correct". NYT: "Oikea viiva näyttää kiskojen välin." -> UUSI: "Oikealla oleva viiva näyttää kiskojen välin."
- [Minor] fi, en, fi-easy, jannite step 5 — at 360 px the line breaks between the length and its factor ("45,8 ·" / "0,01 m"). NYT: "\cdot{{l}}\cdot0{,}01\,\text{m}$" -> UUSI: "\cdot{ {{l}}\cdot0{,}01\,\text{m} }$" (en: 0.01).
- [Minor] for science: jannite tilanne does not say the rod is perpendicular to the field and to its motion. NYT: "kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan." -> UUSI: "${{B}}\,\text{T}$:n magneettikentässä. Kenttä on kohtisuorassa sauvaa ja sen liikettä vastaan."

## Checked
- Read in full: fy7-r-sauva.json (template; fi, en, fi-easy), templates/rutiini.js, the PNG, docs/rutiinit.md.
- Own Playwright captures of site/ (identical to preview/ for fi): both variants, cm-error feedback and opened solution. Opened: fi 360 both, fi 1280 nopeus, en 360 nopeus, fi-easy 360 and 1280 jannite, initial card in dark colour scheme, lesson figure fy7-5/rod at 360.
- 80 draws per language and width: no overflow or page errors. en 1280 and remaining states captured, not opened.
- No values recomputed (science role). Old review reports not read.

## Scores
illustrations 2 · typography 4 · Finnish 4 · accessibility 3
