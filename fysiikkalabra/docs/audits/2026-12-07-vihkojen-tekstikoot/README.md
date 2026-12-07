# Vihkojen tekstikoot yhdeksi järjestelmäksi (työjono 65.3, B 308)

Mitattu fy1-3:n sivulta A5-vihkon tulostustilassa (`print_book.py` BOOK_CSS, px; 1 pt = 1,333 px).

| Osa | Ennen | Nyt |
|---|---|---|
| otsikko h1 | 20 px (15 pt) | 15 pt |
| osio h2 / alaotsikko h3 | 16 / 14 px | 12 pt / 10,5 pt |
| h4 | 17 px | 10,5 pt |
| leipäteksti, luettelot | 12,4 px (9,3 pt) | 9,3 pt |
| "Tällä tunnilla opit" -luettelo ja -otsikko | 12,4 / 16 px | 9,3 pt |
| Pohjatiedot (otsikko, rivit) | 17 px | 9,3 pt |
| Pohdinnan avauskappale (hook) | 17 px | 9,3 pt |
| lihavoitu serif-kysymys | 18 px | 9,3 pt (serif, viiva erottaa) |
| "Pysähdy ja mieti", askeleet | 13 / 14 px | 9,3 pt |
| kuvateksti, Pohjatiedot-rivin käyttörivi, tagit, QR-teksti | 14 / 15 / 11,3 px | 8,2 pt |

Eli kuusi–seitsemän kokoa (12,4 / 13 / 14 / 16 / 17 / 18 px) → viisi: 15 / 12 / 10,5 / 9,3 / 8,2 pt.
Pohjatiedot-rivi ei katkea (`break-inside:avoid`, orphans/widows 2), otsikko pysyy listan mukana, ja koko laatikko
pysyy yhdellä sivulla kun mahtuu. Kuvat: `*-ennen-*.png` ja `*-jalkeen-*.png` (FY1 s. 4, FY5 s. 3, FY8 s. 3; 60 dpi).

Huomio: `booklets/` kasvoi 95 → 170 MB. Kasvu tulee jo mainissa olevasta kansikuvituksesta (#1158), ei tästä
muutoksesta: FY1 osa 1 on 2,23 Mt sekä vanhalla että uudella koodilla (mainin PDF 1,52 Mt).
