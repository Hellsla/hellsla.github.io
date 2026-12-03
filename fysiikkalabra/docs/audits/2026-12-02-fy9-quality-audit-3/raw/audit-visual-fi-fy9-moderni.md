VERDICT: PASS
CONTENT-HASH: 2e764754c22f5030

## Blocking
- none

## Polish
- [Minor] unit.md figure `fotonit` (capture selita-390-2) — at 390 px the whole figure is scaled to about 0.57, so labels ("punainen LED 1,9 eV", "röntgen 60 keV", "logaritminen asteikko") are about 9–10 px and the red-LED marker sits on top of the axis tick — legible only with zoom; at 1280 it is fine (selita-1280-2). Fix: raise the label font in the viewBox or drop the secondary labels ("logaritminen asteikko" can go into the caption) so that the rest can grow.
- [Minor] unit.md "Kaava" paragraph (selita-390-3, "…beeta miinus -hajoamisessa") — the line breaks as "beeta miinus -" leaving a dangling hyphen at the line end. Fix: non-breaking space between "miinus" and "-hajoamisessa" (or "beeta miinus{-}hajoamisessa" with a no-break).
- [Minor] inquiry.json tutki, data table (tutki-390-1) — the table headings "Este / A / B / C" give no quantity or unit; only the text above says "pulssit minuutissa". Fix: heading "Pulssia / min" or a caption stating the unit.
- [Minor] Teoria stage (selita-390-6, after the open `johda` box) — the shared chip row "Mikä vaihe oli vaikein?" appears under a derivation, where steps such as "Kuvaaja" or "Muunnokset" do not apply, and the row is large (5 lines at 390 px). For the shared component, not this unit: show the row only under numeric solutions.
- [Minor] Pohjatiedot (intro-390) — the formula `E = hf` with its trailing comma is set inside the underlined link, so the comma is underlined and the italic math is crowded against it. Fix: put the comma outside the math/link or rephrase the item.

## Checked
- Contact sheets 1, 2, 3, 5; top/intro-390, intro hero (illustration is restrained and clear).
- Ennusta 390-1, 390-2 (predictions, formula rendering, options); tutki-390-1 (table, hints).
- Selita 390-1…7 and selita-1280-2: figures `kartta`, `fotonit` (log axis checked: 12,6 eV, 60 keV and 662 keV positions agree with the scale), `puolitus` (axes labelled, dots at n=1, 2, 3, units absent by design since the quantity is a ratio), `pallo`; kaavat blocks, johda box, Yleisiä virheitä, Kertaa-links.
- Sovella 390-1 and 1280-1 (binding-energy graph), tarkista-390-4 (selitystehtävä graph with truncated axis marked), exercises-390, teacher-390-1.
- Not opened separately: the solution graphs `fy9-moderni-s3-p` and `fy9-moderni-s3-fit` (in sovella/solutions.md; no dedicated capture, only seen as thumbnails if at all), so their labels are unjudged. Decimal commas verified in source (e.g. 939{,}6).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
