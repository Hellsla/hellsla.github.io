VERDICT: FAIL
CONTENT-HASH: bf5dec431549456d

## Blocking
- inquiry.json:13 (last `prior` item) — the item cites the chapter *Atomiydin ja radioaktiivinen hajoaminen* (fy8-8) for annihilation and the two 511 keV photons, but that chapter teaches only beta plus emission. A student who looks back will not find the claim, and the lesson itself first teaches annihilation in Ydinajatus, so the item is not a prerequisite. ennuste-1 (what one coincidence tells) needs the opposite-direction fact to be argued at all. Fix: keep in `prior` only what fy8-8 teaches (beta plus emits a positron, the antiparticle of the electron; cite the chapter) and give the annihilation fact as a given in the Pohdinta/ennuste-1 scenario text ("Kun positroni kohtaa elektronin, ne tuhoutuvat ja syntyy kaksi 511 keV:n fotonia vastakkaisiin suuntiin"), with no chapter citation. Giving it there is not disclosure: the question asks where on the line the source lies, not the direction of the photons.

## Polish
- inquiry.json johtopaatos criterion 2 — the new wording ("kuva muuttuu tarkemmaksi koinsidenssien määrän kasvaessa") is less observable than "tulos vaihtelee sattumalta" and no longer ties to the model values. Better: "kirkkain kohta siirtyi kasvaimeen vasta, kun N oli kymmeniä, ja että N:n kasvaessa kuva tarkentuu" in the language of the lesson.

## Checked
- Criterion 2 edit: still matches the explain prompt and the model answer (line 191); observable enough to self-assess.
- The new item's content is physically correct and the $511\,\text{keV}$ value matches the lesson's later use (exercise 2, tarkistus-3).
- The rest of the diff is unchanged from the version I passed; no other item touched.
- Hash at start and end: bf5dec431549456d.
