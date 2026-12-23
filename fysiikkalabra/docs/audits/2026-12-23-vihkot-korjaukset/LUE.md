# Vihkojen korjaukset 23.12.2026

Korjaa tarkistuksen (`../2026-12-23-tarkistus-vihkot/RAPORTTI.md`) löydökset 1, 2, 4, 5, 7, 8 ja 9 sekä löydöksen 10
teknisen osan. **Vihkoja ei ole julkaistu uudelleen:** `booklets/` on ennallaan, joten Vihkot-sivun PDF:t ovat yhä vialliset.

## Koekuvat

- `01-juurisivu.webp`: neliöjuuret näkyvät (FY5 s. 54, FY7 s. 90).
- `02-luvun-qr.webp`: ehjä luvun QR (kuvasta luettu koneellisesti: ruukkilab.fi/fy1-1.html).
- `03-pysahdy-ja-mieti.webp`: kysymys ja vastaus samalla sivulla (FY1 s. 4–5; ennen vastaus oli erillään).

## Julkaisu

Kun FY1–FY8:n viimeistelyt ovat mainissa, puhtaasta mainista kansiossa `fysiikkalabra/`:

    pip install -r requirements-ci.txt
    python scripts/build.py
    python scripts/publish_booklets.py --jobs 3 --publish

Sen jälkeen `booklets/` commitoidaan omaan PR:ään. Koeajo ilman `--publish`ia (4 ydintä, 3 kurssia rinnakkain) kesti
8–9 minuuttia; sivuston rakennus sitä ennen noin 10 minuuttia.

## Opettajan hyväksymät tekstit (B 762, viety)

**6. Tulostusohje** (`booklets.print_2`): "Tulosta vihkotulostuksena (A4 vaaka, kaksipuolinen, käännä lyhyeltä
reunalta), taita ja nido." en ja fi-easy pysyvällä hyväksynnällä A1.

**12. Painoksen päiväys** etukannen alareunassa: "Painos 23.12.2026" (en "Edition 23 December 2026"), päivä on vihkon
rakennus- eli julkaisupäivä, sama kuin `booklets.json`:iin kirjattu. Näyte: `04-kansi.webp`.

Selkosuomenkielisiä vihkoja ei julkaista vielä (B 762).

## Odottaa opettajan sanoja (ei viety)

**10. Selkosuomen merkintä kanteen:** paikka on valmis. Lisätään `scripts/print_book.py`:n `TEXT["fi-easy"]`-riville
`"lang_mark": "Selkeä suomi"` (ehdotettu teksti).

## Kirjattu, ei korjata nyt

**11. Harmaasävy:** FY4 osa 3 (Ep- ja Ek-pylväät) ja FY6 osa 4 (LEDien käyrät) eivät erotu mustavalkotulosteessa.

## Muuta

- pypdf 7:ssä löytyi korjauksen aikana toinen vika: jos sivuvirrat pakataan jaettujen objektien yhdistämisen jälkeen,
  osa sivuista tulostuu tyhjänä. Järjestys on nyt toisin päin, ja `write_book` pysäyttää ajon, jos sivu menettää sisältönsä.
- Yksi laatikon otsikko jää yhä yksin sivun loppuun (FY8 en osa 2 s. 18, "Answer").
- `segno` puuttui `requirements-ci.txt`:stä.
