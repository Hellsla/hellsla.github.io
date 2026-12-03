VERDICT: FAIL
CONTENT-HASH: 9c23ec6ec989bf25

## Blocking
- [Major] unit.md "Tutki" task "Kaksi pahviputkea" (capture fy9-aallot-stage-tutki-1280-1) — "Puhelimen taajuusanalyysisovellus näytti äänen spektrissä neljä selvää piikkiä" uses taajuusanalyysisovellus, spektri and piikki with no explanation, in the first sentence of the core experimental task; the table header "Piikki" then relies on it. NOTES.md §12: difficult words explained the first time. Fix: "Puhelimen sovellus näytti äänen taajuudet kuvaajana. Kuvaajassa oli neljä korkeaa kohtaa eli piikkiä. Jokainen piikki kertoo yhden taajuuden." Same pass for unexplained terms in unit.md: "Moduulin kaikki ilmiöt…" (moduuli), "pitkittäinen paineaalto", "huojunta", "ominaistaajuus", "kupu" (only the figure legend says "K kupu").
- [Major] "Luvun tärkeät käsitteet" block (`section#kasitteet`, in the DOM of fy9-aallot.html between the intro and "1 Pohdinta") is in no capture: top-390, intro-390/1280 and herata end before it, so its rendering at 390 px cannot be judged (visual verification incomplete). Fix: add a capture of `#kasitteet` at 390 and 1280 to the screenshot set. The lead says "Voit kirjoittaa niiden merkitykset sinulle vahvimmalla kielellä", but the source shows no field to write in; check that the sentence is true.

## Polish
- [Minor] Figure `pilli` at 1280 (selita-1280-2): the figure sits beside a 6-line paragraph; a tall empty left column below it before the Pysähdy box.
- [Minor] Task s3 graphs (inherited from fi audit): model curve of `fy9-aallot-s3-T` starts at ≈0,2 s, dashed over the interpolated range too (not opened at readable size).
- [Minor] Solution chains at 390 px (sovella-390-4): calculations sit in narrow boxes about 160 px wide with a lot of empty space beside; wraps at "110 363 N/m" unnecessarily (shared template; same as fi).
- [Minor] Formula paragraphs "missä …" under Kaava (selita-390-3) are 8–11 sentences in one block; split after "Miinusmerkki…" and after "n = 0, 1, 2" for an S2 reader.
- [Minor] Figure `ominais`: legend "S solmu, K kupu" uses bare abbreviations; spell "solmu (S)" at the first use in the text.

## Checked
Opened: contact-1, -2, -3; top-390; intro-390; intro-1280; selita-390-1,-2,-3,-4,-6; selita-1280-2; sovella-390-4; tutki-1280-1. Figures kartta, pilli, ominais seen in selita captures: legible at 390, geometry correct (ends K, middle S for the open tube). Not opened at full size: s3 graphs, ennusta, exercises, teacher. Fi-easy layout equals fi layout; differences are the key-concepts block and shorter sentences. Key concepts (5, in unit.json) are well chosen and each explained in two short sentences with LaTeX units.

## Scores
illustrations 4 · typography 4 · Finnish (selkeä) 3 · accessibility 4
