# FY9 Teoriatiivistelmä v9.2 (vihkoihin)

Opettajan toimittama valmis PDF (2026-12-17): `FY9-Teoriatiivistelma-v9.2.pdf`, 28 sivua, A4 (210 × 297 mm), 6 Mt:
kansi ja 26 kuvakarttaa (moduulit FY1–FY8 ja YO-vastaustekniikka), Ruukkilabran ja Kiviruukin lukion tunnuksin.
Tiedoston alkuperäinen nimi: `FY9-Teoriatiivistelma-v9.2-A5-tulostuspohja.pdf`.

Opettajan päätös 2026-12-17: julkaistaan A4:nä sellaisenaan, vain suomeksi ("sopii, julkaistaan a4, vain suomeksi").
Tiedostoa ei muokata, eikä sen tekstejä käännetä tai kirjoiteta uudelleen.

Opettajan lupa 2027-01-01 ("Yes, correct the revision booklet and show me the pages"): julkaistavaan vihkoon tehdään
rajatut korjaukset (lista ja vertailukuvat: `docs/audits/2027-01-01-kertausvihko/`). Muuta ei muokata. Alkuperäinen
v9.2 säilyy tässä kansiossa; `python korjaukset/fix.py` (tarvitsee pikepdf-paketin) tekee siitä tiedoston
`booklets/FY9-kertaus-fi.pdf`.

Toteutus (työjono rivi 100): Vihkot-sivulle oma "Kertausvihko"-osio (jaettu muutos: `scripts/booklets.py`, `lang/`,
`booklets/booklets.json` tai vastaava kertausvihkon kirjaus). Sivun otsikko ja kuvaus ovat uusia tekstejä: opettajalle
sanatarkasti ennen yhdistämistä. Tiedosto kopioidaan `booklets/`-kansioon ja `site/vihkot/`-kansion kautta julkaisuun.
