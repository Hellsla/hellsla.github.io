VERDICT: PASS
CONTENT-HASH: ee7aadffa02e5030

## Blocking
(none)

## Polish
- `tulo`, Järkevyys (aiemmalta kierrokselta, ennallaan): kun vastaus on sama kuin raja, "tai yhtä suuri kuin toinen niistä" poistaisi epäselvyyden.

## Checked
- Delta: `osamaara`-variantin rajoitteet s != 200, 300, 400, 500 ja 600 sekä testi s = 601. Tekstit eivät muuttuneet.
- Testit omalla laskulla: 601 : 51 = 11,78 → 12; 399 : 51 = 7,824 → 7,8; 99,9 : 51 = 1,959 → 2,0; 87,5 : 61 = 1,434 → 1,4; 345 : 73 = 4,726 → 4,7. Kaikki täsmäävät.
- Paketin kaikki 1200 riviä laskettu omalla skriptillä (Decimal, puolikas ylöspäin; merkitsevät numerot laskettu lähtöarvoista, kokonaisluvun loppunollia ei lasketa): vastauksissa ja merkitsevien numeroiden määrissä 0 poikkeamaa.
- Yhdelläkään rivillä s ei ole 200, 300, 400, 500 tai 600 eikä t 50, 60, 70, 80 tai 90. Edellisen raportin huomio on korjattu.
- 22 rivillä s päättyy yhteen nollaan (esim. 210 ja 590 m). Tulkinta ei vaikuta: s:ssä on kaksi tai kolme merkitsevää numeroa ja t:ssä kaksi, joten vastaus annetaan aina kahdella.
- Matkat 53,6–599 m, ajat 51–99 s ja nopeudet 1,1–12 m/s sopivat kävelijälle, juoksijalle ja pyöräilijälle.
- Hash sama alussa ja lopussa.
